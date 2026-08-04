
from app import app, db, Bereich, Grundkompetenz, Aufgabe

with app.app_context():


    db.drop_all() #sobald echte nutzer da sind, muss das weg, sonst werden alle daten gelöscht
    db.create_all()

    ag = Bereich(name="AG", beschreibung="Algebra und Geometrie",
                 examen_anzahl=20, examen_grenze=70)
    fa = Bereich(name="FA", beschreibung="Funktionale Abhängigkeiten",
                 examen_anzahl=20, examen_grenze=70)
    an = Bereich(name="AN", beschreibung="Analysis",
                 examen_anzahl=20, examen_grenze=70)
    ws = Bereich(name="WS", beschreibung="Wahrscheinlichkeit und Statistik",
                 examen_anzahl=20, examen_grenze=70)
    db.session.add_all([ag, fa, an, ws])



    # ---------------------------------------------------------------
    # AG - Algebra und Geometrie (14 Grundkompetenzen)
    # ---------------------------------------------------------------

    ag_1_1 = Grundkompetenz(code="AG 1.1", bereich=ag, reihenfolge=1,
        beschreibung="Wissen über die Zahlenmengen, -bereiche ℕ, ℤ, ℚ, ℝ, ℂ verständig einsetzen können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_1_2 = Grundkompetenz(code="AG 1.2", bereich=ag, reihenfolge=2,
        beschreibung="Wissen über algebraische Begriffe angemessen einsetzen können: Variablen, Terme, Formeln, (Un-)Gleichungen, Gleichungssysteme, Äquivalenz, Umformungen, Lösbarkeit",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_2_1 = Grundkompetenz(code="AG 2.1", bereich=ag, reihenfolge=3,
        beschreibung="einfache Terme und Formeln aufstellen, umformen und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_2_2 = Grundkompetenz(code="AG 2.2", bereich=ag, reihenfolge=4,
        beschreibung="lineare Gleichungen aufstellen, interpretieren, umformen/lösen und die Lösung im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_2_3 = Grundkompetenz(code="AG 2.3", bereich=ag, reihenfolge=5,
        beschreibung="quadratische Gleichungen in einer Variablen umformen/lösen, über Lösungsfälle Bescheid wissen, Lösungen und Lösungsfälle (auch geometrisch) deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_2_4 = Grundkompetenz(code="AG 2.4", bereich=ag, reihenfolge=6,
        beschreibung="lineare Ungleichungen aufstellen, interpretieren, umformen/lösen, Lösungen (auch geometrisch) deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_2_5 = Grundkompetenz(code="AG 2.5", bereich=ag, reihenfolge=7,
        beschreibung="lineare Gleichungssysteme in zwei Variablen aufstellen, interpretieren, umformen/lösen, über Lösungsfälle Bescheid wissen, Lösungen und Lösungsfälle (auch geometrisch) deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_3_1 = Grundkompetenz(code="AG 3.1", bereich=ag, reihenfolge=8,
        beschreibung="Vektoren als Zahlentupel verständig einsetzen und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_3_2 = Grundkompetenz(code="AG 3.2", bereich=ag, reihenfolge=9,
        beschreibung="Vektoren geometrisch (als Punkte bzw. Pfeile) deuten und verständig einsetzen können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_3_3 = Grundkompetenz(code="AG 3.3", bereich=ag, reihenfolge=10,
        beschreibung="Definitionen der Rechenoperationen mit Vektoren (Addition, Multiplikation mit einem Skalar, Skalarprodukt) kennen, Rechenoperationen verständig einsetzen und (auch geometrisch) deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_3_4 = Grundkompetenz(code="AG 3.4", bereich=ag, reihenfolge=11,
        beschreibung="Geraden in ℝ² durch Parameterdarstellungen und Gleichungen, in ℝ³ durch Parameterdarstellungen angeben und diese Darstellungen interpretieren können; Lagebeziehungen (zwischen Geraden und zwischen Punkt und Gerade) analysieren, Schnittpunkte ermitteln können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_3_5 = Grundkompetenz(code="AG 3.5", bereich=ag, reihenfolge=12,
        beschreibung="Normalvektoren in ℝ² aufstellen, verständig einsetzen und interpretieren können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_4_1 = Grundkompetenz(code="AG 4.1", bereich=ag, reihenfolge=13,
        beschreibung="Definitionen von Sinus, Cosinus und Tangens im rechtwinkeligen Dreieck kennen und zur Auflösung rechtwinkeliger Dreiecke einsetzen können",
        erklaerung="Platzhalter - Erklärung folgt")

    ag_4_2 = Grundkompetenz(code="AG 4.2", bereich=ag, reihenfolge=14,
        beschreibung="Definitionen von Sinus und Cosinus für Winkel größer als 90° kennen und einsetzen können",
        erklaerung="Platzhalter - Erklärung folgt")

    # ---------------------------------------------------------------
    # FA - Funktionale Abhängigkeiten (35 Grundkompetenzen)
    # ---------------------------------------------------------------

    fa_1_1 = Grundkompetenz(code="FA 1.1", bereich=fa, reihenfolge=1,
        beschreibung="für gegebene Zusammenhänge entscheiden können, ob man sie als Funktionen betrachten kann",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_2 = Grundkompetenz(code="FA 1.2", bereich=fa, reihenfolge=2,
        beschreibung="Formeln als Darstellung von Funktionen interpretieren und dem Funktionstyp zuordnen können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_3 = Grundkompetenz(code="FA 1.3", bereich=fa, reihenfolge=3,
        beschreibung="zwischen tabellarischen und grafischen Darstellungen funktionaler Zusammenhänge wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_4 = Grundkompetenz(code="FA 1.4", bereich=fa, reihenfolge=4,
        beschreibung="aus Tabellen, Graphen und Gleichungen von Funktionen Werte(paare) ermitteln und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_5 = Grundkompetenz(code="FA 1.5", bereich=fa, reihenfolge=5,
        beschreibung="Eigenschaften von Funktionen erkennen, nennen, im Kontext deuten und zum Erstellen von Funktionsgraphen einsetzen können: Monotonie(wechsel), lokale Extrema, Wendepunkte, Periodizität, Achsensymmetrie, asymptotisches Verhalten, Schnittpunkte mit den Achsen",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_6 = Grundkompetenz(code="FA 1.6", bereich=fa, reihenfolge=6,
        beschreibung="Schnittpunkte zweier Funktionsgraphen grafisch und rechnerisch ermitteln und im Kontext interpretieren können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_7 = Grundkompetenz(code="FA 1.7", bereich=fa, reihenfolge=7,
        beschreibung="Funktionen als mathematische Modelle verstehen und damit verständig arbeiten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_8 = Grundkompetenz(code="FA 1.8", bereich=fa, reihenfolge=8,
        beschreibung="durch Gleichungen (Formeln) gegebene Funktionen mit mehreren Veränderlichen im Kontext deuten können, Funktionswerte ermitteln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_1_9 = Grundkompetenz(code="FA 1.9", bereich=fa, reihenfolge=9,
        beschreibung="einen Überblick über die wichtigsten Typen mathematischer Funktionen geben, ihre Eigenschaften vergleichen können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_2_1 = Grundkompetenz(code="FA 2.1", bereich=fa, reihenfolge=10,
        beschreibung="verbal, tabellarisch, grafisch oder durch eine Gleichung (Formel) gegebene lineare Zusammenhänge als lineare Funktionen erkennen bzw. betrachten können; zwischen diesen Darstellungsformen wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_2_2 = Grundkompetenz(code="FA 2.2", bereich=fa, reihenfolge=11,
        beschreibung="aus Tabellen, Graphen und Gleichungen linearer Funktionen Werte(paare) sowie die Parameter k und d ermitteln und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_2_3 = Grundkompetenz(code="FA 2.3", bereich=fa, reihenfolge=12,
        beschreibung="die Wirkung der Parameter k und d kennen und die Parameter in unterschiedlichen Kontexten deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_2_4 = Grundkompetenz(code="FA 2.4", bereich=fa, reihenfolge=13,
        beschreibung="wichtige Eigenschaften kennen und im Kontext deuten können: f(x+1) = f(x) + k; (f(x₂) − f(x₁)) / (x₂ − x₁) = k = f′(x)",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_2_5 = Grundkompetenz(code="FA 2.5", bereich=fa, reihenfolge=14,
        beschreibung="die Angemessenheit einer Beschreibung mittels linearer Funktion bewerten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_2_6 = Grundkompetenz(code="FA 2.6", bereich=fa, reihenfolge=15,
        beschreibung="direkte Proportionalität als lineare Funktion vom Typ f(x) = k · x beschreiben können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_3_1 = Grundkompetenz(code="FA 3.1", bereich=fa, reihenfolge=16,
        beschreibung="verbal, tabellarisch, grafisch oder durch eine Gleichung (Formel) gegebene Zusammenhänge der Art f(x) = a · xᶻ bzw. f(x) = a · xᶻ + b als entsprechende Potenzfunktionen erkennen bzw. betrachten können; zwischen diesen Darstellungsformen wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_3_2 = Grundkompetenz(code="FA 3.2", bereich=fa, reihenfolge=17,
        beschreibung="aus Tabellen, Graphen und Gleichungen dieser Funktionen Werte(paare) sowie die Parameter a und b ermitteln und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_3_3 = Grundkompetenz(code="FA 3.3", bereich=fa, reihenfolge=18,
        beschreibung="die Wirkung der Parameter a und b kennen und die Parameter im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_3_4 = Grundkompetenz(code="FA 3.4", bereich=fa, reihenfolge=19,
        beschreibung="indirekte Proportionalität als Potenzfunktion vom Typ f(x) = a/x (bzw. f(x) = a · x⁻¹) beschreiben können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_4_1 = Grundkompetenz(code="FA 4.1", bereich=fa, reihenfolge=20,
        beschreibung="typische Verläufe von Graphen in Abhängigkeit vom Grad der Polynomfunktion (er)kennen",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_4_2 = Grundkompetenz(code="FA 4.2", bereich=fa, reihenfolge=21,
        beschreibung="zwischen tabellarischen und grafischen Darstellungen von Zusammenhängen dieser Art wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_4_3 = Grundkompetenz(code="FA 4.3", bereich=fa, reihenfolge=22,
        beschreibung="aus Tabellen, Graphen und Gleichungen von Polynomfunktionen Funktionswerte, aus Tabellen und Graphen sowie aus einer quadratischen Funktionsgleichung Argumentwerte ermitteln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_4_4 = Grundkompetenz(code="FA 4.4", bereich=fa, reihenfolge=23,
        beschreibung="den Zusammenhang zwischen dem Grad der Polynomfunktion und der Anzahl der (möglichen) Null-, Extrem- und Wendestellen wissen",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_5_1 = Grundkompetenz(code="FA 5.1", bereich=fa, reihenfolge=24,
        beschreibung="verbal, tabellarisch, grafisch oder durch eine Gleichung (Formel) gegebene exponentielle Zusammenhänge als Exponentialfunktion erkennen bzw. betrachten können; zwischen diesen Darstellungsformen wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_5_2 = Grundkompetenz(code="FA 5.2", bereich=fa, reihenfolge=25,
        beschreibung="aus Tabellen, Graphen und Gleichungen von Exponentialfunktionen Werte(paare) ermitteln und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_5_3 = Grundkompetenz(code="FA 5.3", bereich=fa, reihenfolge=26,
        beschreibung="die Wirkung der Parameter a und b bzw. λ kennen und die Parameter in unterschiedlichen Kontexten deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_5_4 = Grundkompetenz(code="FA 5.4", bereich=fa, reihenfolge=27,
        beschreibung="wichtige Eigenschaften (f(x+1) = b · f(x); [eˣ]′ = eˣ) kennen und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_5_5 = Grundkompetenz(code="FA 5.5", bereich=fa, reihenfolge=28,
        beschreibung="die Begriffe Halbwertszeit und Verdoppelungszeit kennen, die entsprechenden Werte berechnen und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_5_6 = Grundkompetenz(code="FA 5.6", bereich=fa, reihenfolge=29,
        beschreibung="die Angemessenheit einer Beschreibung mittels Exponentialfunktion bewerten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_6_1 = Grundkompetenz(code="FA 6.1", bereich=fa, reihenfolge=30,
        beschreibung="grafisch oder durch eine Gleichung (Formel) gegebene Zusammenhänge der Art f(x) = a · sin(b · x) als allgemeine Sinusfunktion erkennen bzw. betrachten können; zwischen diesen Darstellungsformen wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_6_2 = Grundkompetenz(code="FA 6.2", bereich=fa, reihenfolge=31,
        beschreibung="aus Graphen und Gleichungen von allgemeinen Sinusfunktionen Werte(paare) ermitteln und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_6_3 = Grundkompetenz(code="FA 6.3", bereich=fa, reihenfolge=32,
        beschreibung="die Wirkung der Parameter a und b kennen und die Parameter im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_6_4 = Grundkompetenz(code="FA 6.4", bereich=fa, reihenfolge=33,
        beschreibung="Periodizität als charakteristische Eigenschaft kennen und im Kontext deuten können",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_6_5 = Grundkompetenz(code="FA 6.5", bereich=fa, reihenfolge=34,
        beschreibung="wissen, dass cos(x) = sin(x + π/2)",
        erklaerung="Platzhalter - Erklärung folgt")

    fa_6_6 = Grundkompetenz(code="FA 6.6", bereich=fa, reihenfolge=35,
        beschreibung="wissen, dass gilt: [sin(x)]′ = cos(x), [cos(x)]′ = −sin(x)",
        erklaerung="Platzhalter - Erklärung folgt")

    # ---------------------------------------------------------------
    # AN - Analysis (10 Grundkompetenzen)
    # ---------------------------------------------------------------

    an_1_1 = Grundkompetenz(code="AN 1.1", bereich=an, reihenfolge=1,
        beschreibung="absolute und relative (prozentuelle) Änderungsmaße unterscheiden und angemessen verwenden können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_1_2 = Grundkompetenz(code="AN 1.2", bereich=an, reihenfolge=2,
        beschreibung="den Zusammenhang Differenzenquotient (mittlere Änderungsrate) – Differenzialquotient („momentane“ bzw. lokale Änderungsrate) auf der Grundlage eines intuitiven Grenzwertbegriffs kennen und diese Konzepte (verbal sowie in formaler Schreibweise) auch kontextbezogen anwenden können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_1_3 = Grundkompetenz(code="AN 1.3", bereich=an, reihenfolge=3,
        beschreibung="den Differenzen- und Differenzialquotienten in verschiedenen Kontexten deuten und entsprechende Sachverhalte durch den Differenzen- bzw. Differenzialquotienten beschreiben können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_2_1 = Grundkompetenz(code="AN 2.1", bereich=an, reihenfolge=4,
        beschreibung="einfache Regeln des Differenzierens kennen und anwenden können: Potenzregel, Summenregel, Regeln für [k · f(x)]′ und [f(k · x)]′",
        erklaerung="Platzhalter - Erklärung folgt")

    an_3_1 = Grundkompetenz(code="AN 3.1", bereich=an, reihenfolge=5,
        beschreibung="die Begriffe Ableitungsfunktion und Stammfunktion kennen und zur Beschreibung von Funktionen einsetzen können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_3_2 = Grundkompetenz(code="AN 3.2", bereich=an, reihenfolge=6,
        beschreibung="den Zusammenhang zwischen Funktion und Ableitungsfunktion (bzw. Funktion und Stammfunktion) in deren grafischer Darstellung (er)kennen und beschreiben können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_3_3 = Grundkompetenz(code="AN 3.3", bereich=an, reihenfolge=7,
        beschreibung="Eigenschaften von Funktionen mithilfe der Ableitung(sfunktion) beschreiben können: Monotonie, lokale Extrema, Links- und Rechtskrümmung, Wendestellen",
        erklaerung="Platzhalter - Erklärung folgt")

    an_4_1 = Grundkompetenz(code="AN 4.1", bereich=an, reihenfolge=8,
        beschreibung="den Begriff des bestimmten Integrals als Grenzwert einer Summe von Produkten deuten und beschreiben können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_4_2 = Grundkompetenz(code="AN 4.2", bereich=an, reihenfolge=9,
        beschreibung="einfache Regeln des Integrierens kennen und anwenden können: Potenzregel, Summenregel, ∫ k · f(x) dx, ∫ f(k · x) dx; bestimmte Integrale von Polynomfunktionen ermitteln können",
        erklaerung="Platzhalter - Erklärung folgt")

    an_4_3 = Grundkompetenz(code="AN 4.3", bereich=an, reihenfolge=10,
        beschreibung="das bestimmte Integral in verschiedenen Kontexten deuten und entsprechende Sachverhalte durch Integrale beschreiben können",
        erklaerung="Platzhalter - Erklärung folgt")

    # ---------------------------------------------------------------
    # WS - Wahrscheinlichkeit und Statistik (11 Grundkompetenzen)
    # ---------------------------------------------------------------

    ws_1_1 = Grundkompetenz(code="WS 1.1", bereich=ws, reihenfolge=1,
        beschreibung="Werte aus tabellarischen und elementaren grafischen Darstellungen ablesen (bzw. zusammengesetzte Werte ermitteln) und im jeweiligen Kontext angemessen interpretieren können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_1_2 = Grundkompetenz(code="WS 1.2", bereich=ws, reihenfolge=2,
        beschreibung="Tabellen und einfache statistische Grafiken erstellen, zwischen Darstellungsformen wechseln können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_1_3 = Grundkompetenz(code="WS 1.3", bereich=ws, reihenfolge=3,
        beschreibung="statistische Kennzahlen (absolute und relative Häufigkeiten; arithmetisches Mittel, Median, Modus, Quartile, Spannweite, empirische Varianz/Standardabweichung) im jeweiligen Kontext interpretieren können; die angeführten Kennzahlen für einfache Datensätze ermitteln können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_1_4 = Grundkompetenz(code="WS 1.4", bereich=ws, reihenfolge=4,
        beschreibung="Definition und wichtige Eigenschaften des arithmetischen Mittels und des Medians angeben und nutzen, Quartile ermitteln und interpretieren können, die Entscheidung für die Verwendung einer bestimmten Kennzahl begründen können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_2_1 = Grundkompetenz(code="WS 2.1", bereich=ws, reihenfolge=5,
        beschreibung="Grundraum (Menge der möglichen Versuchsausgänge) und Ereignisse in angemessenen Situationen verbal bzw. formal angeben können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_2_2 = Grundkompetenz(code="WS 2.2", bereich=ws, reihenfolge=6,
        beschreibung="relative Häufigkeit als Schätzwert von Wahrscheinlichkeit verwenden und anwenden können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_2_3 = Grundkompetenz(code="WS 2.3", bereich=ws, reihenfolge=7,
        beschreibung="Wahrscheinlichkeiten unter der Verwendung der Laplace-Annahme (Laplace-Wahrscheinlichkeit) berechnen und interpretieren können, Additionsregel und Multiplikationsregel anwenden und interpretieren können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_2_4 = Grundkompetenz(code="WS 2.4", bereich=ws, reihenfolge=8,
        beschreibung="Binomialkoeffizienten berechnen und interpretieren können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_3_1 = Grundkompetenz(code="WS 3.1", bereich=ws, reihenfolge=9,
        beschreibung="die Begriffe Zufallsvariable, (Wahrscheinlichkeits-)Verteilung, Erwartungswert und Standardabweichung verständig deuten und einsetzen können",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_3_2 = Grundkompetenz(code="WS 3.2", bereich=ws, reihenfolge=10,
        beschreibung="Binomialverteilung als Modell einer diskreten Verteilung kennen – Erwartungswert sowie Varianz/Standardabweichung binomialverteilter Zufallsgrößen ermitteln können, Wahrscheinlichkeitsverteilung binomialverteilter Zufallsgrößen angeben können, Arbeiten mit der Binomialverteilung in anwendungsorientierten Bereichen",
        erklaerung="Platzhalter - Erklärung folgt")

    ws_3_3 = Grundkompetenz(code="WS 3.3", bereich=ws, reihenfolge=11,
        beschreibung="Situationen erkennen und beschreiben können, in denen mit Binomialverteilung modelliert werden kann",
        erklaerung="Platzhalter - Erklärung folgt")

    # ---------------------------------------------------------------
    # Alle 70 auf einmal in den "Einkaufswagen"
    # ---------------------------------------------------------------
    db.session.add_all([
        ag_1_1, ag_1_2, ag_2_1, ag_2_2, ag_2_3, ag_2_4, ag_2_5,
        ag_3_1, ag_3_2, ag_3_3, ag_3_4, ag_3_5, ag_4_1, ag_4_2,
        fa_1_1, fa_1_2, fa_1_3, fa_1_4, fa_1_5, fa_1_6, fa_1_7, fa_1_8, fa_1_9,
        fa_2_1, fa_2_2, fa_2_3, fa_2_4, fa_2_5, fa_2_6,
        fa_3_1, fa_3_2, fa_3_3, fa_3_4,
        fa_4_1, fa_4_2, fa_4_3, fa_4_4,
        fa_5_1, fa_5_2, fa_5_3, fa_5_4, fa_5_5, fa_5_6,
        fa_6_1, fa_6_2, fa_6_3, fa_6_4, fa_6_5, fa_6_6,
        an_1_1, an_1_2, an_1_3, an_2_1,
        an_3_1, an_3_2, an_3_3, an_4_1, an_4_2, an_4_3,
        ws_1_1, ws_1_2, ws_1_3, ws_1_4,
        ws_2_1, ws_2_2, ws_2_3, ws_2_4,
        ws_3_1, ws_3_2, ws_3_3,
    ])



    aufg1 = Aufgabe(
            aufgabenstellung="Welche der folgenden Zahlen ist eine irrationale Zahl?",
            optionen='["3/4", "Wurzel aus 2", "0,5", "-7"]',
            loesung="Wurzel aus 2",
            loesungsweg="Platzhalter - Lösungsweg folgt",
            ist_basics=True,
            grundkompetenzen=[ag_1_1]
        )
    db.session.add(aufg1)

    db.session.commit()
    print("Seed fertig!")