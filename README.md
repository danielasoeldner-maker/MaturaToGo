# MaturaToGo

Lern-App für die österreichische Mathe-Matura (AHS). Schüler:innen üben Aufgaben nach Grundkompetenzen und sehen, wie gut sie welchen Bereich beherrschen.

**Status:** Prototyp funktioniert. Der adaptive Algorithmus zur Aufgabenauswahl ist in Arbeit.

## Funktionen

- Registrierung und Login, Passwörter werden gehasht gespeichert
- Aufgaben aus der Datenbank anzeigen, Antwort auswählen und auswerten
- Sofortiges Feedback (grün/rot) per JavaScript, ohne die Seite neu zu laden
- Nächste Aufgabe wird per `fetch` vom Backend geholt
- Jede Antwort wird gespeichert (wer, welche Aufgabe, richtig/falsch, wann)
- Beherrschungsgrad pro Grundkompetenz („Du beherrschst AG 1.1 zu X %“)

## Technik

- **Backend:** Python, Flask (Routen, Templates mit Vererbung, Formulare)
- **Datenbank:** SQLite mit SQLAlchemy; Datenmodell selbst entworfen (Bereiche → Grundkompetenzen → Aufgaben, Antworten, Nutzer), Seed-Skript zum Befüllen
- **Frontend:** HTML, CSS, JavaScript
- **Versionierung:** Git, GitHub

## Starten

```bash
cd MaturaToGoCode
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
flask run
```

## Wie das Projekt entstanden ist

Ich habe MaturaToGo im Sommer 2026 nach einem eigenen Lernplan gebaut: zu jedem Schritt zuerst das Konzept in einem Kurs gelernt (u. a. Flask-Tutorials, MDN, freeCodeCamp), dann selbst in der App umgesetzt.

Den Python-Code habe ich mit KI-Unterstützung geschrieben, ihn aber geprüft, verstanden und angepasst. Java programmiere ich im Studium an der TU Wien ohne KI.

## Nächste Schritte

- Adaptiver Algorithmus: schwache Grundkompetenzen öfter abfragen
- Falsch beantwortete Aufgaben früher wiederholen
- Fortschrittsbalken und persönliches Dashboard
- Automatisierte Tests (pytest)