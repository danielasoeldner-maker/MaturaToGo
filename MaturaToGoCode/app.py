import json
import random
import re
import os

from flask import Flask, render_template, url_for, request, flash, redirect, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user, login_required
from datetime import datetime, timedelta
from sqlalchemy import func

ANWEISUNGEN = {
    "mc_1ausN":       "Wähle die richtige Antwort.",
    "mc_2aus5":       "Wähle die beiden richtigen Antworten.",
    "zahleneingabe":  "Gib das Ergebnis ein.",
    "lueckentext":    "Wähle für jede Lücke die passende Option.",
    "zuordnung":      "Ordne jeder Aussage die passende Antwort zu.",
    "selbstkontrolle":"Löse die Aufgabe und vergleiche mit der Musterlösung.",
}

app = Flask(__name__)

app.config['REMEMBER_COOKIE_DURATION'] = timedelta(days=30)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///maturatogo.db'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-nur-lokal')  # Für Flash-Meldungen und Sessions
db = SQLAlchemy(app)
login_manager = LoginManager(app)

class Lernstand(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)
    aufgabe_id = db.Column(db.Integer, db.ForeignKey('aufgabe.id'), primary_key=True)
    richtig_in_folge = db.Column(db.Integer, default=0)
    abgehakt = db.Column(db.Boolean, default=False)
    
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    avatar = db.Column(db.String(20), nullable=False, default='default.jpg')
    password_hash = db.Column(db.String(200), nullable=False)
    punkte = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"User('{self.username}')"


class Bereich(db.Model):
    name = db.Column(db.String(10), primary_key=True)          # "AG", "FA", "AN", "WS"
    beschreibung = db.Column(db.Text, nullable=False)
    examen_anzahl = db.Column(db.Integer, nullable=False)
    examen_grenze = db.Column(db.Integer, nullable=False)
    grundkompetenzen = db.relationship('Grundkompetenz', backref='bereich')

    def __repr__(self):
        return f"Bereich('{self.name}')"


class Grundkompetenz(db.Model):
    code = db.Column(db.String(10), primary_key=True)          # "AG 1.1"
    bereich_name = db.Column(db.String(10), db.ForeignKey('bereich.name'), nullable=False)
    beschreibung = db.Column(db.Text, nullable=False)
    erklaerung = db.Column(db.Text, nullable=False)            # die ~2 Seiten Lehrtext
    reihenfolge = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"Grundkompetenz('{self.code}')"


# Zwischentabelle für m:n — eine Zeile = "Aufgabe X prüft Grundkompetenz Y"
aufgabe_gk = db.Table(
    'aufgabe_gk',
    db.Column('aufgabe_id', db.Integer, db.ForeignKey('aufgabe.id'), primary_key=True),
    db.Column('gk_code', db.String(10), db.ForeignKey('grundkompetenz.code'), primary_key=True),
)


class Aufgabe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    typ = db.Column(db.String(20), nullable=False, default="mc_1ausN")
    aufgabenstellung = db.Column(db.Text, nullable=False)
    loesung = db.Column(db.Text, nullable=False)
    loesungsweg = db.Column(db.Text, nullable=True)
    optionen = db.Column(db.Text, nullable=True)               # vorerst als JSON-Text
    ist_basics = db.Column(db.Boolean, default=False)
    grundkompetenzen = db.relationship('Grundkompetenz', secondary=aufgabe_gk, backref='aufgaben')
    kennung = db.Column(db.String(30), unique=True, nullable=False)
    bild = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f"Aufgabe({self.id})"


class Beantwortet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)       # ← Linie zu user
    aufgabe_id = db.Column(db.Integer, db.ForeignKey('aufgabe.id'), nullable=False) # ← Linie zu Aufgabe
    war_richtig = db.Column(db.Boolean, nullable=False)
    zeitpunkt = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    user = db.relationship('User', backref='beantwortungen')
    aufgabe = db.relationship('Aufgabe', backref='beantwortungen')

    def __repr__(self):
        return f"Beantwortet(user={self.user_id}, aufgabe={self.aufgabe_id}, richtig={self.war_richtig})"


class BereichsStatus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    bereich_name = db.Column(db.String(10), db.ForeignKey('bereich.name'), nullable=False)
    badge = db.Column(db.Boolean, nullable=False, default=False)   # Examen bestanden = Auszeichnung
    __table_args__ = (db.UniqueConstraint('user_id', 'bereich_name'),)

    def __repr__(self):
        return f"BereichsStatus(user={self.user_id}, bereich='{self.bereich_name}', badge={self.badge})"


with app.app_context():
    db.create_all()


def beherrschung_abgehakt(user):
    """Pro GK: Fortschritt in %. Abgehakt = voll, einmal richtig = halb."""
    ergebnis = {}

    alle_gks = Grundkompetenz.query.all()
    for gk in alle_gks:
        aufgaben = Aufgabe.query.filter(
            Aufgabe.grundkompetenzen.any(code=gk.code),
            Aufgabe.ist_basics == False
        ).all()

        if not aufgaben:
            continue

        gesamt = len(aufgaben)
        punkte = 0.0
        for aufgabe in aufgaben:
            lernstand = Lernstand.query.filter_by(
                user_id=user.id, aufgabe_id=aufgabe.id
            ).first()
            if lernstand:
                if lernstand.abgehakt:
                    punkte += 1.0          # 2x richtig → voll
                elif lernstand.richtig_in_folge == 1:
                    punkte += 0.5          # 1x richtig → halb

        prozent = round(punkte / gesamt * 100)
        ergebnis[gk.code] = prozent

    return ergebnis

def beherrschung_alle(user):
    ergebnisse = (
        db.session.query(
            aufgabe_gk.c.gk_code,
            func.count().label("gesamt"),
            func.sum(func.cast(Beantwortet.war_richtig, db.Integer)).label("richtig")
        )
        .join(Aufgabe, Aufgabe.id == Beantwortet.aufgabe_id)
        .join(aufgabe_gk, aufgabe_gk.c.aufgabe_id == Aufgabe.id)
        .filter(Beantwortet.user_id == user.id)
        .group_by(aufgabe_gk.c.gk_code)
        .all()
    )

    beherrschung = {}
    for gk_code, gesamt, richtig in ergebnisse:
        prozent = round((richtig or 0) / gesamt * 100)
        beherrschung[gk_code] = prozent
    return beherrschung

def naechste_aufgabe(user, aufgaben, letzte_id=None):
    nie_gesehen = []
    falsch = []
    einmal_richtig = []

    for aufgabe in aufgaben:
        lernstand = Lernstand.query.filter_by(
            user_id=user.id, aufgabe_id=aufgabe.id
        ).first()

        if lernstand is None:
            nie_gesehen.append(aufgabe)
        elif lernstand.abgehakt:
            continue
        elif lernstand.richtig_in_folge == 0:
            falsch.append(aufgabe)
        else:
            einmal_richtig.append(aufgabe)

    for topf in (nie_gesehen, falsch, einmal_richtig):
        if topf:
            auswahl = [a for a in topf if a.id != letzte_id]
            if not auswahl:
                auswahl = topf
            return random.choice(auswahl)

    return None


def naechste_aufgabe_random(user, aufgaben, letzte_id=None):
    # nur nicht-abgehakte Aufgaben
    offen = []
    for aufgabe in aufgaben:
        lernstand = Lernstand.query.filter_by(
            user_id=user.id, aufgabe_id=aufgabe.id
        ).first()
        if lernstand is None or not lernstand.abgehakt:
            offen.append(aufgabe)

    if not offen:
        return None                     # alles abgehakt → fertig

    # nicht dieselbe zweimal (außer nur eine übrig)
    auswahl = [a for a in offen if a.id != letzte_id]
    if not auswahl:
        auswahl = offen

    return random.choice(auswahl)


@app.route("/")
def startseite():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        benutzername = request.form["username"]
        passwort = request.form["password"]

        # 1. User in der Datenbank suchen
        user = User.query.filter_by(username=benutzername).first()

        # 2. Prüfen: Gibt es ihn UND stimmt das Passwort?
        if user and check_password_hash(user.password_hash, passwort):
            remember = "remember" in request.form    
            login_user(user, remember=remember) 
            return redirect(url_for("estart"))  # Nach dem Login zur Startseite für eingeloggte User
        
        else:
            flash("Falscher Name oder Passwort", "error")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        benutzername = request.form["username"]
        email = request.form["email"]
        passwort = request.form["password"]
        
        if User.query.filter_by(username=benutzername).first():      
         flash("Benutzername ist bereits vergeben.")               
         return render_template("register.html")    
     
     
        if User.query.filter_by(email=email).first():          
         flash("E-Mail ist bereits registriert.")            
         return render_template("register.html")            



        passwort_hash = generate_password_hash(passwort, method="pbkdf2")

        neuer_user = User(username=benutzername, email=email, password_hash=passwort_hash)
        db.session.add(neuer_user)
        db.session.commit()
        login_user(neuer_user)                    # ← direkt einloggen
        return redirect(url_for("estart"))        # ← direkt zur Startseite
    return render_template("register.html")


@app.route("/lernmodus")
def lernmodus():
    return render_template("lernmodus.html")


@app.route("/basicmodus")
def basicmodus():
    return render_template("basicmodus.html")


@app.route("/maturamodus")
def maturamodus():
    return render_template("maturamodus.html")


@app.route("/ebasicmodus")
@login_required
def ebasicmodus():
    aufgabe = Aufgabe.query.first()
    optionen = json.loads(aufgabe.optionen)
    return render_template("eingeloggt/ebasicmodus.html", aufgabe=aufgabe, optionen=optionen)

@app.route("/ematuramodus")
@login_required
def ematuramodus():
    letzte_id = request.args.get("letzte", type=int)      # ← aus URL: ?letzte=42

    alle_aufgaben = Aufgabe.query.filter_by(ist_basics=False).all()
    if not alle_aufgaben:
        flash("Momentan sind keine Aufgaben verfügbar.")
        return redirect(url_for("estart"))

    aufgabe = naechste_aufgabe(current_user, alle_aufgaben, letzte_id=letzte_id)   # ← mitgeben

    if aufgabe is None:
        flash("Super! Du hast alle Aufgaben abgeschlossen! 🎉")
        return redirect(url_for("estart"))

    daten = json.loads(aufgabe.optionen) if aufgabe.optionen else None
    if daten is not None and isinstance(daten, list):
        random.shuffle(daten)

    teile = None
    luecken = None
    if aufgabe.typ == "lueckentext":
        teile = re.split(r'\[\[\d+\]\]', daten["text"])
        luecken = daten["luecken"]

    return render_template("eingeloggt/ematuramodus.html",
                           aufgabe=aufgabe, daten=daten,
                           teile=teile, luecken=luecken)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("startseite"))

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/estart")
@login_required
def estart():
    beherrschung = beherrschung_alle(current_user)
    return render_template("eingeloggt/estart.html", beherrschung=beherrschung)

@app.route("/ebasicstart")
@login_required
def ebasicstart():
    return render_template("eingeloggt/ebasicstart.html")

@app.route("/ematurastart")
@login_required
def ematurastart():
    return render_template("eingeloggt/ematurastart.html")

@app.route("/antwort-speichern", methods=["POST"])
@login_required
def antwort_speichern():
    daten = request.get_json()
    aufgabe_id = daten["aufgabe_id"]
    war_richtig = daten["war_richtig"]

    # 1. Antwort in Historie speichern (wie bisher)
    neue_antwort = Beantwortet(
        user_id=current_user.id,
        aufgabe_id=aufgabe_id,
        war_richtig=war_richtig
    )
    db.session.add(neue_antwort)

    # 2. Lernstand suchen oder neu anlegen
    lernstand = Lernstand.query.filter_by(
        user_id=current_user.id,
        aufgabe_id=aufgabe_id
    ).first()

    if lernstand is None:
        lernstand = Lernstand(
            user_id=current_user.id,
            aufgabe_id=aufgabe_id,
            richtig_in_folge=0,
            abgehakt=False
        )
        db.session.add(lernstand)

    # 3. Lernstand aktualisieren
    if war_richtig:
        lernstand.richtig_in_folge += 1
        if lernstand.richtig_in_folge >= 2:
            lernstand.abgehakt = True
    else:
        lernstand.richtig_in_folge = 0

    db.session.commit()
    return jsonify({"war_richtig": war_richtig})

@app.context_processor
def anweisungen_bereitstellen():
    return {"anweisungen": ANWEISUNGEN}

@app.route("/egkuebersicht")
@login_required
def egkuebersicht():
    grundkompetenzen = Grundkompetenz.query.order_by(
        Grundkompetenz.bereich_name,
        Grundkompetenz.reihenfolge
    ).all()
    return render_template("eingeloggt/egkuebersicht.html", grundkompetenzen=grundkompetenzen)

@app.route("/egkmodus/<gk_code>")
@login_required
def egkmodus(gk_code):
    letzte_id = request.args.get("letzte", type=int)      # ← aus URL

    aufgaben = Aufgabe.query.filter(
        Aufgabe.grundkompetenzen.any(code=gk_code),
        Aufgabe.ist_basics == False
    ).all()

    if not aufgaben:
        flash(f"Zu {gk_code} gibt es noch keine Matura-Aufgaben.")
        return redirect(url_for("egkuebersicht"))

    aufgabe = naechste_aufgabe_random(current_user, aufgaben, letzte_id=letzte_id)   # ← random-Version

    if aufgabe is None:
        flash(f"Du hast alle Aufgaben zu {gk_code} abgeschlossen!")
        return redirect(url_for("egkuebersicht"))

    daten = json.loads(aufgabe.optionen) if aufgabe.optionen else None
    if daten is not None and isinstance(daten, list):
        random.shuffle(daten)

    teile = None
    luecken = None
    if aufgabe.typ == "lueckentext":
        teile = re.split(r'\[\[\d+\]\]', daten["text"])
        luecken = daten["luecken"]

    return render_template("eingeloggt/egkmodus.html",
                           aufgabe=aufgabe, daten=daten, gk_code=gk_code,
                           teile=teile, luecken=luecken)
    
@app.route("/ezuordnung/<kennung>")
@login_required
def ezuordnung(kennung):
    aufgabe = Aufgabe.query.filter_by(kennung=kennung).first()
    daten = json.loads(aufgabe.optionen)      # {"links": [...], "rechts": [...]}
    return render_template("eingeloggt/ezuordnung.html", aufgabe=aufgabe, daten=daten)

@app.route("/ezahl/<kennung>")
@login_required
def ezahl(kennung):
    aufgabe = Aufgabe.query.filter_by(kennung=kennung).first()
    return render_template("eingeloggt/ezahl.html", aufgabe=aufgabe)

@app.route("/eluecke/<kennung>")
@login_required
def eluecke(kennung):
    aufgabe = Aufgabe.query.filter_by(kennung=kennung).first()
    daten = json.loads(aufgabe.optionen)
    teile = re.split(r'\[\[\d+\]\]', daten["text"])
    return render_template("eingeloggt/eluecke.html",
                           aufgabe=aufgabe, teile=teile, luecken=daten["luecken"])