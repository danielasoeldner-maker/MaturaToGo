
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



    # ---------------------------------------------------------------
    # AG 1.1 / Maturamodus
    # ---------------------------------------------------------------

    ag_1_1_m1 = Aufgabe(
        kennung="ag_1_1_m1",
        typ="mc_1ausN",
        aufgabenstellung="Welche der folgenden Zahlen ist eine irrationale Zahl?",
        optionen=r'["\\(\\frac{3}{4}\\)", "\\(\\sqrt{2}\\)", "\\(0{,}5\\)", "\\(-7\\)", "\\(\\sqrt{9}\\)"]',
        loesung=r"\(\sqrt{2}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m1)

    ag_1_1_m2 = Aufgabe(
        kennung="ag_1_1_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Für zwei ganze Zahlen \(a\) und \(b\) gilt: \(a < 0\) und \(b = -3 \cdot a\). Welcher der nachstehenden Ausdrücke ergibt in jedem Fall eine natürliche Zahl?",
        optionen=r'["\\(a + b\\)", "\\(a - b\\)", "\\(a \\cdot b\\)", "\\(\\frac{a}{b}\\)", "\\(\\frac{b}{a}\\)"]',
        loesung=r"\(a + b\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m2)

    ag_1_1_m3 = Aufgabe(
        kennung="ag_1_1_m3",
        typ="mc_1ausN",
        aufgabenstellung="Gegeben sind sechs Aussagen zu Zahlen und Zahlenmengen. Kreuzen Sie die zutreffende Aussage an.",
        optionen=r'["\\(\\sqrt{16}\\) ist eine irrationale Zahl.", "\\(\\frac{-8}{4}\\) ist eine ganze Zahl.", "Jede reelle Zahl ist auch eine rationale Zahl.", "Die Zahl \\(0{,}25\\) liegt in \\(\\mathbb{R}\\), aber nicht in \\(\\mathbb{Q}\\).", "Die Zahl \\(\\pi\\) liegt in \\(\\mathbb{Q}\\).", "Es gibt keine Zahlenmenge, die \\(\\mathbb{R}\\) umfasst."]',
        loesung=r"\(\frac{-8}{4}\) ist eine ganze Zahl.",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m3)

    ag_1_1_m4 = Aufgabe(
        kennung="ag_1_1_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben sind die Mengen \(A = \{x \in \mathbb{N} \mid 3 < x < 8\}\) und \(B = \{x \in \mathbb{Q} \mid 3 < x < 8\}\). Kreuzen Sie die zutreffende Aussage an.",
        optionen=r'["\\(A\\) ist eine Teilmenge von \\(B\\).", "\\(B\\) ist eine Teilmenge von \\(A\\).", "Die Mengen \\(A\\) und \\(B\\) enthalten gleich viele Zahlen.", "Die Menge \\(A\\) enthält unendlich viele Zahlen.", "Die Menge \\(B\\) enthält genau vier Zahlen."]',
        loesung=r"\(A\) ist eine Teilmenge von \(B\).",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m4)

    ag_1_1_m5 = Aufgabe(
        kennung="ag_1_1_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Für zwei natürliche Zahlen \(a\) und \(b\) gilt: \(b > a\). Welche Aussage über die Differenz \(a - b\) trifft in jedem Fall zu?",
        optionen=r'["\\(a - b\\) ist eine natürliche Zahl.", "\\(a - b\\) ist eine ganze Zahl, aber keine natürliche Zahl.", "\\(a - b\\) ist eine rationale Zahl, aber keine ganze Zahl.", "\\(a - b\\) ist eine irrationale Zahl.", "\\(a - b\\) ist keine reelle Zahl."]',
        loesung=r"\(a - b\) ist eine ganze Zahl, aber keine natürliche Zahl.",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m5)
    
    # --- AG 1.1 | mc_2aus5 ----------------------------------------

    ag_1_1_m6 = Aufgabe(
        kennung="ag_1_1_m6",
        typ="mc_2aus5",
        aufgabenstellung="Kreuzen Sie die beiden irrationalen Zahlen an.",
        optionen=r'["\\(\\sqrt{5}\\)", "\\(\\frac{7}{2}\\)", "\\(\\pi\\)", "\\(-3\\)", "\\(\\sqrt{36}\\)"]',
        loesung=r'["\\(\\sqrt{5}\\)", "\\(\\pi\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m6)

    ag_1_1_m7 = Aufgabe(
        kennung="ag_1_1_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Für zwei ganze Zahlen \(a\) und \(b\) gilt: \(a < 0 < b\). Kreuzen Sie die beiden Aussagen an, die in jedem Fall zutreffen.",
        optionen=r'["\\(a + b \\in \\mathbb{Z}\\)", "\\(a \\cdot b \\in \\mathbb{N}\\)", "\\(a - b \\in \\mathbb{N}\\)", "\\(\\frac{a}{b} \\in \\mathbb{Z}\\)", "\\(\\frac{a}{b} \\in \\mathbb{Q}\\)"]',
        loesung=r'["\\(a + b \\in \\mathbb{Z}\\)", "\\(\\frac{a}{b} \\in \\mathbb{Q}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m7)


# --- AG 1.1 | mc_2aus5 mit Bild -------------------------------

    ag_1_1_m8 = Aufgabe(
        kennung="ag_1_1_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Auf der nachstehenden Zahlengeraden sind fünf Zahlen \(A\) bis \(E\) markiert. Kreuzen Sie die beiden Zahlen an, die in \(\mathbb{Z}\) liegen.",
        bild="ag_1_1_m8.png",
        optionen=r'["\\(A\\)", "\\(B\\)", "\\(C\\)", "\\(D\\)", "\\(E\\)"]',
        loesung=r'["\\(B\\)", "\\(D\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m8)
    
# --- AG 1.1 | zuordnung ---------------------------------------

    ag_1_1_m9 = Aufgabe(
        kennung="ag_1_1_m9",
        typ="zuordnung",
        aufgabenstellung="Ordnen Sie jeder der vier angeführten Zahlen die zutreffende Beschreibung aus A bis F zu.",
        optionen=r'{"links": ["\\(\\sqrt{49}\\)", "\\(-\\frac{6}{2}\\)", "\\(\\sqrt{7}\\)", "\\(\\frac{3}{8}\\)"], "rechts": ["natürliche Zahl", "ganze Zahl, aber keine natürliche Zahl", "rationale Zahl, aber keine ganze Zahl", "irrationale Zahl", "komplexe Zahl, aber keine reelle Zahl", "keine Zahl"]}',
        loesung=r'["A", "B", "D", "C"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m9)
    
    # --- AG 1.1 | zahleneingabe -----------------------------------

    ag_1_1_m10 = Aufgabe(
        kennung="ag_1_1_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Menge \(A = \{x \in \mathbb{Z} \mid -3 < x \leq 4\}\). Geben Sie die Anzahl der Elemente dieser Menge an.",
        optionen=None,
        loesung="7",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m10)

    ag_1_1_m11 = Aufgabe(
        kennung="ag_1_1_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben sind die sechs Zahlen \(\sqrt{16}\), \(-\frac{5}{2}\), \(0\), \(\pi\), \(\frac{7}{7}\) und \(\sqrt{3}\). Geben Sie an, wie viele dieser Zahlen ganze Zahlen sind.",
        optionen=None,
        loesung="3",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m11)
# ---------------------------------------------------------------
    # AG 1.2 | Maturamodus
    # ---------------------------------------------------------------

    ag_1_2_m1 = Aufgabe(
        kennung="ag_1_2_m1",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist der Term \(\frac{x + 2}{x - 5}\). Kreuzen Sie die größtmögliche Definitionsmenge dieses Terms in \(\mathbb{R}\) an.",
        optionen=r'["\\(\\mathbb{R} \\setminus \\{5\\}\\)", "\\(\\mathbb{R} \\setminus \\{-5\\}\\)", "\\(\\mathbb{R} \\setminus \\{-2\\}\\)", "\\(\\mathbb{R} \\setminus \\{-2; 5\\}\\)", "\\(\\mathbb{R}\\)"]',
        loesung=r"\(\mathbb{R} \setminus \{5\}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m1)

    ag_1_2_m2 = Aufgabe(
        kennung="ag_1_2_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist der Term \(\sqrt{x - 3}\). Kreuzen Sie die größtmögliche Definitionsmenge dieses Terms in \(\mathbb{R}\) an.",
        optionen=r'["\\([3; +\\infty[\\)", "\\(]3; +\\infty[\\)", "\\(]-\\infty; 3]\\)", "\\(\\mathbb{R} \\setminus \\{3\\}\\)", "\\(\\mathbb{R}\\)"]',
        loesung=r"\([3; +\infty[\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m2)

    ag_1_2_m3 = Aufgabe(
        kennung="ag_1_2_m3",
        typ="mc_1ausN",
        aufgabenstellung=r"Welche der nachstehenden Gleichungen in \(x\) hat keine Lösung in \(\mathbb{R}\)?",
        optionen=r'["\\(x^2 = 7\\)", "\\(x^2 + 4 = 0\\)", "\\(x^2 - 4 = 0\\)", "\\(x^3 = -8\\)", "\\(2 \\cdot x = 0\\)"]',
        loesung=r"\(x^2 + 4 = 0\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m3)

    ag_1_2_m4 = Aufgabe(
        kennung="ag_1_2_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Gleichung \(x^2 = 5 \cdot x\). Welche der nachstehenden Umformungen ist keine Äquivalenzumformung?",
        optionen=r'["Division beider Seiten durch \\(x\\)", "Subtraktion von \\(5 \\cdot x\\) auf beiden Seiten", "Addition von \\(3\\) auf beiden Seiten", "Multiplikation beider Seiten mit \\(2\\)", "Vertauschen der beiden Seiten"]',
        loesung=r"Division beider Seiten durch \(x\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m4)

    ag_1_2_m5 = Aufgabe(
        kennung="ag_1_2_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Für \(a > 0\) ist der Term \(\sqrt[3]{a^2}\) gegeben. Welcher der nachstehenden Ausdrücke ist gleich diesem Term?",
        optionen=r'["\\(a^{\\frac{2}{3}}\\)", "\\(a^{\\frac{3}{2}}\\)", "\\(a^{\\frac{1}{6}}\\)", "\\(a^6\\)", "\\(a^{-\\frac{2}{3}}\\)"]',
        loesung=r"\(a^{\frac{2}{3}}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m5)

# --- AG 1.2 | mc_2aus5 ----------------------------------------

    ag_1_2_m6 = Aufgabe(
        kennung="ag_1_2_m6",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist der Term \(\frac{x + 1}{(x - 2) \cdot (x + 5)}\). Kreuzen Sie die beiden Werte an, für die dieser Term nicht definiert ist.",
        optionen=r'["\\(x = 2\\)", "\\(x = -5\\)", "\\(x = -1\\)", "\\(x = 0\\)", "\\(x = 5\\)"]',
        loesung=r'["\\(x = 2\\)", "\\(x = -5\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m6)

    ag_1_2_m7 = Aufgabe(
        kennung="ag_1_2_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Kreuzen Sie die beiden Gleichungen an, die keine Lösung in \(\mathbb{R}\) haben.",
        optionen=r'["\\(x^2 = -9\\)", "\\(x^2 = 9\\)", "\\(\\sqrt{x} = -2\\)", "\\(x + 4 = 4\\)", "\\(x^3 = -27\\)"]',
        loesung=r'["\\(x^2 = -9\\)", "\\(\\sqrt{x} = -2\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m7)

# --- AG 1.2 | mc_2aus5 mit Bild -------------------------------

    ag_1_2_m8 = Aufgabe(
        kennung="ag_1_2_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Die nachstehende Abbildung zeigt eine Teilmenge von \(\mathbb{R}\) auf der Zahlengeraden. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        bild="ag_1_2_m8.png",
        optionen=r'["Die Zahl 2 gehört zur dargestellten Menge.", "Die Zahl 5 gehört zur dargestellten Menge.", "Die Zahl 3,5 gehört zur dargestellten Menge.", "Die Zahl 1,5 gehört zur dargestellten Menge.", "Die dargestellte Menge enthält endlich viele Zahlen."]',
        loesung=r'["Die Zahl 2 gehört zur dargestellten Menge.", "Die Zahl 3,5 gehört zur dargestellten Menge."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m8)
    
    # --- AG 1.2 | zuordnung ---------------------------------------

    ag_1_2_m9 = Aufgabe(
        kennung="ag_1_2_m9",
        typ="zuordnung",
        aufgabenstellung=r"Ordnen Sie jedem der vier Terme die größtmögliche Definitionsmenge in \(\mathbb{R}\) aus A bis F zu.",
        optionen=r'{"links": ["\\(\\frac{1}{x - 4}\\)", "\\(\\sqrt{x - 4}\\)", "\\(\\frac{1}{x + 4}\\)", "\\(x^2 - 4\\)"], "rechts": ["\\(\\mathbb{R} \\setminus \\{4\\}\\)", "\\([4; +\\infty[\\)", "\\(\\mathbb{R} \\setminus \\{-4\\}\\)", "\\(\\mathbb{R}\\)", "\\(]-\\infty; 4]\\)", "\\(\\mathbb{R} \\setminus \\{-4; 4\\}\\)"]}',
        loesung=r'["A", "B", "C", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m9)
    
    # --- AG 1.2 | zahleneingabe -----------------------------------

    ag_1_2_m10 = Aufgabe(
        kennung="ag_1_2_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist der Term \(\frac{1}{x - 3} + \frac{1}{x + 5}\). Geben Sie die Anzahl jener reellen Zahlen an, für die dieser Term nicht definiert ist.",
        optionen=None,
        loesung="2",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m10)

    ag_1_2_m11 = Aufgabe(
        kennung="ag_1_2_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist der Term \(\sqrt{x - 7}\). Geben Sie die kleinste reelle Zahl \(x\) an, für die dieser Term definiert ist.",
        optionen=None,
        loesung="7",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m11)
    # ---------------------------------------------------------------
    # AG 2.1 | Maturamodus
    # ---------------------------------------------------------------

    ag_2_1_m1 = Aufgabe(
        kennung="ag_2_1_m1",
        typ="mc_1ausN",
        aufgabenstellung=r"Für den Flächeninhalt \(A\) eines Dreiecks gilt: \(A = \frac{a \cdot h}{2}\). Kreuzen Sie den Ausdruck an, der sich beim Umformen nach \(h\) ergibt.",
        optionen=r'["\\(h = \\frac{2 \\cdot A}{a}\\)", "\\(h = \\frac{A}{2 \\cdot a}\\)", "\\(h = \\frac{2 \\cdot a}{A}\\)", "\\(h = \\frac{A \\cdot a}{2}\\)", "\\(h = A - \\frac{a}{2}\\)"]',
        loesung=r"\(h = \frac{2 \cdot A}{a}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m1)

    ag_2_1_m2 = Aufgabe(
        kennung="ag_2_1_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Ein Artikel kostet \(p\) Euro. Der Preis wird um \(15\ \%\) gesenkt. Welcher Term beschreibt den neuen Preis in Euro?",
        optionen=r'["\\(0{,}85 \\cdot p\\)", "\\(0{,}15 \\cdot p\\)", "\\(1{,}15 \\cdot p\\)", "\\(p - 15\\)", "\\(\\frac{p}{0{,}85}\\)"]',
        loesung=r"\(0{,}85 \cdot p\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m2)

    ag_2_1_m3 = Aufgabe(
        kennung="ag_2_1_m3",
        typ="mc_1ausN",
        aufgabenstellung=r"Für die monatlichen Kosten \(K\) eines Handytarifs in Euro gilt: \(K(x) = 12 + 0{,}08 \cdot x\). Dabei ist \(x\) die Anzahl der Gesprächsminuten pro Monat. Was beschreibt die Zahl \(0{,}08\) in diesem Zusammenhang?",
        optionen=r'["die monatliche Grundgebühr in Euro", "die Kosten pro Gesprächsminute in Euro", "die Gesamtkosten bei einer Gesprächsminute in Euro", "die Anzahl der Freiminuten pro Monat", "die Kosten für 100 Gesprächsminuten in Euro"]',
        loesung="die Kosten pro Gesprächsminute in Euro",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m3)

    ag_2_1_m4 = Aufgabe(
        kennung="ag_2_1_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Ein Anfangskapital \(K_0\) wird \(n\) Jahre lang mit dem gleichbleibenden Zinssatz \(i\) verzinst. Welche Formel beschreibt das Endkapital \(K_n\)?",
        optionen=r'["\\(K_0 \\cdot (1 + i)^n\\)", "\\(K_0 \\cdot (1 + i \\cdot n)\\)", "\\(K_0 \\cdot i^n\\)", "\\(K_0 + (1 + i)^n\\)", "\\(K_0 \\cdot (1 - i)^n\\)"]',
        loesung=r"\(K_0 \cdot (1 + i)^n\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m4)

    ag_2_1_m5 = Aufgabe(
        kennung="ag_2_1_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Welcher der nachstehenden Terme ist für alle \(x \in \mathbb{R}\) gleich dem Term \((x + 3)^2 - 9\)?",
        optionen=r'["\\(x \\cdot (x + 6)\\)", "\\(x^2\\)", "\\(x \\cdot (x + 3)\\)", "\\(x^2 + 18\\)", "\\(x^2 - 6 \\cdot x\\)"]',
        loesung=r"\(x \cdot (x + 6)\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m5)

# --- AG 2.1 | mc_2aus5 ----------------------------------------

    ag_2_1_m6 = Aufgabe(
        kennung="ag_2_1_m6",
        typ="mc_2aus5",
        aufgabenstellung=r"Kreuzen Sie die beiden Terme an, die für alle \(x \in \mathbb{R}\) gleich dem Term \((x - 4) \cdot (x + 4)\) sind.",
        optionen=r'["\\(x^2 + 16\\)", "\\(x^2 - 16\\)", "\\((x - 4)^2\\)", "\\((x + 4) \\cdot (x - 4)\\)", "\\(x^2 - 8 \\cdot x + 16\\)"]',
        loesung=r'["\\(x^2 - 16\\)", "\\((x + 4) \\cdot (x - 4)\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m6)

    ag_2_1_m7 = Aufgabe(
        kennung="ag_2_1_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Für die Gesamtkosten \(K\) eines Betriebs in Euro gilt: \(K(x) = 250 + 4 \cdot x\). Dabei ist \(x\) die produzierte Stückzahl. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Bei 50 Stück betragen die Kosten 250 Euro.", "Die Fixkosten betragen 250 Euro.", "Bei doppelter Stückzahl verdoppeln sich die Kosten.", "Die Kosten pro zusätzlich produziertem Stück betragen 4 Euro.", "Die Kosten pro Stück betragen 250 Euro."]',
        loesung=r'["Die Fixkosten betragen 250 Euro.", "Die Kosten pro zusätzlich produziertem Stück betragen 4 Euro."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m7)
    
# --- AG 2.1 | mc_2aus5 mit Bild -------------------------------

    ag_2_1_m8 = Aufgabe(
        kennung="ag_2_1_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Die nachstehende Abbildung zeigt ein Rechteck mit den Seitenlängen \(x\) und \(x + 3\). Kreuzen Sie die beiden Terme an, die den Umfang dieses Rechtecks beschreiben.",
        bild="ag_2_1_m8.png",
        optionen=r'["\\(4 \\cdot x + 6\\)", "\\(x \\cdot (x + 3)\\)", "\\(2 \\cdot (2 \\cdot x + 3)\\)", "\\(2 \\cdot x + 3\\)", "\\(x^2 + 3 \\cdot x\\)"]',
        loesung=r'["\\(4 \\cdot x + 6\\)", "\\(2 \\cdot (2 \\cdot x + 3)\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m8)
    
    # --- AG 2.1 | zuordnung ---------------------------------------

    ag_2_1_m9 = Aufgabe(
        kennung="ag_2_1_m9",
        typ="zuordnung",
        aufgabenstellung=r"Ein Rechteck hat die Seitenlängen \(a\) und \(b\), wobei \(a > b\) gilt. Ordnen Sie jedem der vier Terme die zutreffende Bedeutung aus A bis F zu.",
        optionen=r'{"links": ["\\(2 \\cdot (a + b)\\)", "\\(a \\cdot b\\)", "\\(a + b\\)", "\\(2 \\cdot a\\)"], "rechts": ["Umfang des Rechtecks", "Flächeninhalt des Rechtecks", "halber Umfang des Rechtecks", "Summe der beiden längeren Seiten", "Länge der Diagonale", "halber Flächeninhalt des Rechtecks"]}',
        loesung=r'["A", "B", "C", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m9)
    
    # --- AG 2.1 | zahleneingabe -----------------------------------

    ag_2_1_m10 = Aufgabe(
        kennung="ag_2_1_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Für den Umfang \(U\) eines Rechtecks gilt: \(U = 2 \cdot (a + b)\). Berechnen Sie den Umfang für \(a = 12\) und \(b = 5\).",
        optionen=None,
        loesung="34",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m10)

    ag_2_1_m11 = Aufgabe(
        kennung="ag_2_1_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Ein Artikel kostet \(240\) Euro. Der Preis wird um \(35\ \%\) gesenkt. Berechnen Sie den neuen Preis in Euro.",
        optionen=None,
        loesung="156",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m11)
# ---------------------------------------------------------------
    # AG 2.2 | Maturamodus
    # ---------------------------------------------------------------

    ag_2_2_m1 = Aufgabe(
        kennung="ag_2_2_m1",
        typ="mc_1ausN",
        aufgabenstellung=r"Ein Taxiunternehmen verrechnet eine Grundgebühr von \(4\) Euro und zusätzlich \(1{,}20\) Euro pro gefahrenem Kilometer. Gesucht ist jene Fahrtstrecke \(x\) (in Kilometern), für die der Fahrpreis genau \(22\) Euro beträgt. Welche Gleichung beschreibt diesen Sachverhalt?",
        optionen=r'["\\(4 + 1{,}20 \\cdot x = 22\\)", "\\(4 \\cdot x + 1{,}20 = 22\\)", "\\((4 + 1{,}20) \\cdot x = 22\\)", "\\(4 + 1{,}20 = 22 \\cdot x\\)", "\\(1{,}20 \\cdot x - 4 = 22\\)"]',
        loesung=r"\(4 + 1{,}20 \cdot x = 22\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m1)

    ag_2_2_m2 = Aufgabe(
        kennung="ag_2_2_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Gleichung \(3 \cdot (x - 2) = 2 \cdot x + 5\). Kreuzen Sie die Lösung dieser Gleichung an.",
        optionen=r'["\\(x = 11\\)", "\\(x = 1\\)", "\\(x = -1\\)", "\\(x = -11\\)", "\\(x = 3\\)"]',
        loesung=r"\(x = 11\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m2)

    ag_2_2_m3 = Aufgabe(
        kennung="ag_2_2_m3",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Gleichung \(a \cdot x + b = 0\) mit \(a \neq 0\). Welcher Ausdruck gibt die Lösung dieser Gleichung an?",
        optionen=r'["\\(x = -\\frac{b}{a}\\)", "\\(x = \\frac{b}{a}\\)", "\\(x = \\frac{a}{b}\\)", "\\(x = -\\frac{a}{b}\\)", "\\(x = b - a\\)"]',
        loesung=r"\(x = -\frac{b}{a}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m3)

    ag_2_2_m4 = Aufgabe(
        kennung="ag_2_2_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Für die monatlichen Kosten eines Mobilfunktarifs in Euro gilt: \(9 + 0{,}05 \cdot x\), wobei \(x\) die Anzahl der versendeten SMS ist. Die Gleichung \(9 + 0{,}05 \cdot x = 24\) hat die Lösung \(x = 300\). Was bedeutet diese Lösung im gegebenen Zusammenhang?",
        optionen=r'["Bei 300 versendeten SMS betragen die monatlichen Kosten 24 Euro.", "Bei 300 versendeten SMS betragen die monatlichen Kosten 9 Euro.", "Für 24 Euro können 9 SMS versendet werden.", "Die monatliche Grundgebühr beträgt 300 Euro.", "Jede versendete SMS kostet 300 Cent."]',
        loesung="Bei 300 versendeten SMS betragen die monatlichen Kosten 24 Euro.",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m4)

    ag_2_2_m5 = Aufgabe(
        kennung="ag_2_2_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Welche der nachstehenden Gleichungen in \(x\) hat unendlich viele Lösungen in \(\mathbb{R}\)?",
        optionen=r'["\\(2 \\cdot (x + 1) = 2 \\cdot x + 2\\)", "\\(2 \\cdot (x + 1) = 2 \\cdot x + 3\\)", "\\(2 \\cdot x + 1 = x + 1\\)", "\\(x + 5 = 5\\)", "\\(3 \\cdot x = 0\\)"]',
        loesung=r"\(2 \cdot (x + 1) = 2 \cdot x + 2\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m5)

# --- AG 2.2 | mc_2aus5 ----------------------------------------

    ag_2_2_m6 = Aufgabe(
        kennung="ag_2_2_m6",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist die Gleichung \(4 \cdot x - 8 = 12\). Kreuzen Sie die beiden Gleichungen an, die zu dieser Gleichung äquivalent sind.",
        optionen=r'["\\(4 \\cdot x = 4\\)", "\\(4 \\cdot x = 20\\)", "\\(2 \\cdot x - 4 = 12\\)", "\\(x - 2 = 3\\)", "\\(x = 20\\)"]',
        loesung=r'["\\(4 \\cdot x = 20\\)", "\\(x - 2 = 3\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m6)

    ag_2_2_m7 = Aufgabe(
        kennung="ag_2_2_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Für die monatlichen Kosten eines Mobilfunktarifs in Euro gilt: \(K(x) = 15 + 0{,}10 \cdot x\). Dabei ist \(x\) die Anzahl der versendeten SMS. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Bei 0 versendeten SMS entstehen keine Kosten.", "Die monatliche Grundgebühr beträgt 15 Euro.", "Jede versendete SMS kostet 15 Cent.", "Bei 100 versendeten SMS betragen die Kosten 25 Euro.", "Bei 200 versendeten SMS sind die Kosten doppelt so hoch wie bei 100 SMS."]',
        loesung=r'["Die monatliche Grundgebühr beträgt 15 Euro.", "Bei 100 versendeten SMS betragen die Kosten 25 Euro."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m7)
    
# --- AG 2.2 | mc_2aus5 mit Bild -------------------------------

    ag_2_2_m8 = Aufgabe(
        kennung="ag_2_2_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Eine Strecke der Länge 30 ist gemäß der nachstehenden Abbildung unterteilt. Kreuzen Sie die beiden Gleichungen an, die der Berechnung von \(x\) dienen.",
        bild="ag_2_2_m8.png",
        optionen=r'["\\(2 \\cdot x = 30\\)", "\\(2 \\cdot x + 6 = 30\\)", "\\(x + 6 = 30\\)", "\\(x + x + 6 = 30\\)", "\\(2 \\cdot (x + 6) = 30\\)"]',
        loesung=r'["\\(2 \\cdot x + 6 = 30\\)", "\\(x + x + 6 = 30\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m8)
    
    # --- AG 2.2 | zuordnung ---------------------------------------

    ag_2_2_m9 = Aufgabe(
        kennung="ag_2_2_m9",
        typ="zuordnung",
        aufgabenstellung=r"Ordnen Sie jeder der vier Gleichungen ihre Lösung aus A bis F zu.",
        optionen=r'{"links": ["\\(2 \\cdot x + 6 = 10\\)", "\\(3 \\cdot x = -6\\)", "\\(x - 5 = 0\\)", "\\(4 \\cdot x + 2 = 2\\)"], "rechts": ["\\(x = 2\\)", "\\(x = -2\\)", "\\(x = 5\\)", "\\(x = 0\\)", "\\(x = -5\\)", "\\(x = 8\\)"]}',
        loesung=r'["A", "B", "C", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m9)
    
    # --- AG 2.2 | zahleneingabe -----------------------------------

    ag_2_2_m10 = Aufgabe(
        kennung="ag_2_2_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Gleichung \(5 \cdot (x - 3) = 2 \cdot x + 9\). Berechnen Sie die Lösung dieser Gleichung.",
        optionen=None,
        loesung="8",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m10)

    ag_2_2_m11 = Aufgabe(
        kennung="ag_2_2_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Ein Taxiunternehmen verrechnet eine Grundgebühr von \(4\) Euro und zusätzlich \(1{,}20\) Euro pro gefahrenem Kilometer. Berechnen Sie jene Fahrtstrecke in Kilometern, für die der Fahrpreis genau \(22\) Euro beträgt.",
        optionen=None,
        loesung="15",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m11)
    # ---------------------------------------------------------------
    # AG 2.3 | Maturamodus
    # ---------------------------------------------------------------

    ag_2_3_m1 = Aufgabe(
        kennung="ag_2_3_m1",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Gleichung \(x^2 - 5 \cdot x + 6 = 0\). Kreuzen Sie die Lösungsmenge dieser Gleichung in \(\mathbb{R}\) an.",
        optionen=r'["\\(L = \\{2; 3\\}\\)", "\\(L = \\{-2; -3\\}\\)", "\\(L = \\{1; 6\\}\\)", "\\(L = \\{-1; -6\\}\\)", "\\(L = \\{5; 6\\}\\)"]',
        loesung=r"\(L = \{2; 3\}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m1)

    ag_2_3_m2 = Aufgabe(
        kennung="ag_2_3_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Gleichung \(x^2 + 4 \cdot x + c = 0\) mit \(c \in \mathbb{R}\). Für welchen Wert von \(c\) hat diese Gleichung genau eine Lösung in \(\mathbb{R}\)?",
        optionen=r'["\\(c = 4\\)", "\\(c = -4\\)", "\\(c = 0\\)", "\\(c = 2\\)", "\\(c = 16\\)"]',
        loesung=r"\(c = 4\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m2)

    ag_2_3_m3 = Aufgabe(
        kennung="ag_2_3_m3",
        typ="mc_1ausN",
        aufgabenstellung=r"Welche der nachstehenden quadratischen Gleichungen in \(x\) hat keine Lösung in \(\mathbb{R}\)?",
        optionen=r'["\\(x^2 + 2 \\cdot x + 5 = 0\\)", "\\(x^2 + 2 \\cdot x - 5 = 0\\)", "\\(x^2 - 4 = 0\\)", "\\(x^2 = 0\\)", "\\(x^2 + 2 \\cdot x + 1 = 0\\)"]',
        loesung=r"\(x^2 + 2 \cdot x + 5 = 0\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m3)

    ag_2_3_m4 = Aufgabe(
        kennung="ag_2_3_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Die Gleichung \(x^2 + b \cdot x + c = 0\) mit \(b, c \in \mathbb{R}\) hat genau zwei voneinander verschiedene Lösungen in \(\mathbb{R}\). Was gilt in diesem Fall für die Diskriminante \(D = b^2 - 4 \cdot c\)?",
        optionen=r'["\\(D > 0\\)", "\\(D = 0\\)", "\\(D < 0\\)", "\\(D \\geq 0\\)", "\\(D \\leq 0\\)"]',
        loesung=r"\(D > 0\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m4)

    ag_2_3_m5 = Aufgabe(
        kennung="ag_2_3_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Eine quadratische Gleichung in \(x\) hat die Lösungen \(x_1 = -1\) und \(x_2 = 4\). Welche der nachstehenden Gleichungen trifft auf diesen Sachverhalt zu?",
        optionen=r'["\\(x^2 - 3 \\cdot x - 4 = 0\\)", "\\(x^2 + 3 \\cdot x - 4 = 0\\)", "\\(x^2 - 3 \\cdot x + 4 = 0\\)", "\\(x^2 + 5 \\cdot x + 4 = 0\\)", "\\(x^2 - 5 \\cdot x + 4 = 0\\)"]',
        loesung=r"\(x^2 - 3 \cdot x - 4 = 0\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m5)


    
# --- AG 2.3 | mc_2aus5 ----------------------------------------

    ag_2_3_m6 = Aufgabe(
        kennung="ag_2_3_m6",
        typ="mc_2aus5",
        aufgabenstellung=r"Kreuzen Sie die beiden Gleichungen an, die genau eine Lösung in \(\mathbb{R}\) haben.",
        optionen=r'["\\(x^2 - 9 = 0\\)", "\\(x^2 - 6 \\cdot x + 9 = 0\\)", "\\(x^2 + 9 = 0\\)", "\\(x^2 + 6 \\cdot x + 5 = 0\\)", "\\(x^2 = 0\\)"]',
        loesung=r'["\\(x^2 - 6 \\cdot x + 9 = 0\\)", "\\(x^2 = 0\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m6)

    ag_2_3_m7 = Aufgabe(
        kennung="ag_2_3_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Die Gleichung \(x^2 + p \cdot x + 8 = 0\) mit \(p \in \mathbb{R}\) hat die Lösungen \(x_1 = 2\) und \(x_2 = 4\). Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["\\(p = 6\\)", "\\(p = -6\\)", "Die Summe der beiden Lösungen ist 8.", "Das Produkt der beiden Lösungen ist 8.", "Die Diskriminante der Gleichung ist 0."]',
        loesung=r'["\\(p = -6\\)", "Das Produkt der beiden Lösungen ist 8."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m7)
    
# --- AG 2.3 | mc_2aus5 mit Bild -------------------------------

    ag_2_3_m8 = Aufgabe(
        kennung="ag_2_3_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Die nachstehende Abbildung zeigt den Graphen einer quadratischen Funktion \(f\). Betrachtet wird die Gleichung \(f(x) = 0\). Kreuzen Sie die beiden zutreffenden Aussagen an.",
        bild="ag_2_3_m8.png",
        optionen=r'["Die zugehörige Gleichung hat genau zwei Lösungen in \\(\\mathbb{R}\\).", "Die zugehörige Gleichung hat keine Lösung in \\(\\mathbb{R}\\).", "Die Lösungen der zugehörigen Gleichung sind 1 und 5.", "Die Diskriminante der zugehörigen Gleichung ist negativ.", "Die Lösungen der zugehörigen Gleichung sind 0 und 3."]',
        loesung=r'["Die zugehörige Gleichung hat genau zwei Lösungen in \\(\\mathbb{R}\\).", "Die Lösungen der zugehörigen Gleichung sind 1 und 5."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m8)
    
    # --- AG 2.3 | zuordnung ---------------------------------------

    ag_2_3_m9 = Aufgabe(
        kennung="ag_2_3_m9",
        typ="zuordnung",
        aufgabenstellung=r"Ordnen Sie jeder der vier quadratischen Gleichungen ihre Lösungsmenge in \(\mathbb{R}\) aus A bis F zu.",
        optionen=r'{"links": ["\\(x^2 - 4 = 0\\)", "\\(x^2 + 4 = 0\\)", "\\(x^2 - 4 \\cdot x + 4 = 0\\)", "\\(x^2 - x - 6 = 0\\)"], "rechts": ["\\(L = \\{-2; 2\\}\\)", "\\(L = \\{\\}\\)", "\\(L = \\{2\\}\\)", "\\(L = \\{-2; 3\\}\\)", "\\(L = \\{-4; 4\\}\\)", "\\(L = \\{0; 4\\}\\)"]}',
        loesung=r'["A", "B", "C", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m9)
    
    # --- AG 2.3 | zahleneingabe -----------------------------------

    ag_2_3_m10 = Aufgabe(
        kennung="ag_2_3_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Gleichung \(x^2 - 7 \cdot x + 12 = 0\). Geben Sie die größere der beiden Lösungen an.",
        optionen=None,
        loesung="4",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m10)

    ag_2_3_m11 = Aufgabe(
        kennung="ag_2_3_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Gleichung \(x^2 + 6 \cdot x + c = 0\) mit \(c \in \mathbb{R}\). Berechnen Sie jenen Wert von \(c\), für den diese Gleichung genau eine Lösung in \(\mathbb{R}\) hat.",
        optionen=None,
        loesung="9",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m11)
    # ---------------------------------------------------------------
    # AG 2.4 | Maturamodus
    # ---------------------------------------------------------------

    ag_2_4_m1 = Aufgabe(
        kennung="ag_2_4_m1",
        typ="mc_1ausN",
        aufgabenstellung=r"An einem Schulausflug nehmen \(S\) Schülerinnen und Schüler sowie \(B\) Begleitpersonen teil. Die Anzahl der Schülerinnen und Schüler ist höchstens das 8-Fache der Anzahl der Begleitpersonen. Welche Ungleichung beschreibt diesen Zusammenhang?",
        optionen=r'["\\(S \\geq 8 \\cdot B\\)", "\\(8 \\cdot S \\leq B\\)", "\\(S \\leq 8 \\cdot B\\)", "\\(S \\leq \\frac{B}{8}\\)", "\\(S + B \\leq 8\\)"]',
        loesung=r"\(S \leq 8 \cdot B\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m1)

    ag_2_4_m2 = Aufgabe(
        kennung="ag_2_4_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Ungleichung \(-3 \cdot x + 7 \geq 1\). Kreuzen Sie die Lösungsmenge dieser Ungleichung in \(\mathbb{R}\) an.",
        optionen=r'["\\(]-\\infty; 2]\\)", "\\([2; +\\infty[\\)", "\\(]-\\infty; -2]\\)", "\\([-2; +\\infty[\\)", "\\(]-\\infty; 2[\\)"]',
        loesung=r"\(]-\infty; 2]\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m2)

    ag_2_4_m3 = Aufgabe(
        kennung="ag_2_4_m3",
        typ="mc_1ausN",
        aufgabenstellung=r"Ein Haushalt vergleicht zwei Erdgasanbieter. Anbieter A verrechnet jährlich \(300\) Euro Grundgebühr und \(3\) Cent pro kWh, Anbieter B verrechnet \(420\) Euro Grundgebühr und \(2{,}4\) Cent pro kWh. Die Ungleichung \(0{,}024 \cdot x + 420 < 0{,}03 \cdot x + 300\) hat die Lösung \(x > 20\,000\). Was bedeutet diese Lösung im gegebenen Zusammenhang?",
        optionen=r'["Bei einem Jahresverbrauch von mehr als 20 000 kWh ist Anbieter A günstiger.", "Bei einem Jahresverbrauch von weniger als 20 000 kWh ist Anbieter B günstiger.", "Anbieter B ist bei jedem Jahresverbrauch günstiger.", "Bei einem Jahresverbrauch von mehr als 20 000 kWh ist Anbieter B günstiger.", "Bei einem Jahresverbrauch von genau 20 000 kWh spart man 20 000 Euro."]',
        loesung="Bei einem Jahresverbrauch von mehr als 20 000 kWh ist Anbieter B günstiger.",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m3)

    ag_2_4_m4 = Aufgabe(
        kennung="ag_2_4_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist die Ungleichung \(2 \cdot x - 3 \cdot y \leq 12\). Welches der nachstehenden Zahlenpaare \((x \mid y)\) ist eine Lösung dieser Ungleichung?",
        optionen=r'["\\((9 \\mid 1)\\)", "\\((3 \\mid -2)\\)", "\\((10 \\mid 0)\\)", "\\((8 \\mid -1)\\)", "\\((7 \\mid -3)\\)"]',
        loesung=r"\((3 \mid -2)\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m4)

    ag_2_4_m5 = Aufgabe(
        kennung="ag_2_4_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben sind zwei lineare Ungleichungen: \(\text{I}: 2 \cdot x + 5 > 1\) und \(\text{II}: -x + 4 \geq 0\). Gesucht sind alle reellen Zahlen \(x\), die beide Ungleichungen erfüllen. Kreuzen Sie das zutreffende Intervall an.",
        optionen=r'["\\([-2; 4[\\)", "\\(]-2; 4[\\)", "\\([-2; 4]\\)", "\\(]-\\infty; -2[\\)", "\\(]-2; 4]\\)"]',
        loesung=r"\(]-2; 4]\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m5)

# --- AG 2.4 | mc_2aus5 ----------------------------------------

    ag_2_4_m6 = Aufgabe(
        kennung="ag_2_4_m6",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist die Ungleichung \(x + 2 \cdot y \geq 6\). Kreuzen Sie die beiden Zahlenpaare \((x \mid y)\) an, die Lösungen dieser Ungleichung sind.",
        optionen=r'["\\((6 \\mid 0)\\)", "\\((1 \\mid 1)\\)", "\\((2 \\mid 2)\\)", "\\((0 \\mid 2)\\)", "\\((4 \\mid -1)\\)"]',
        loesung=r'["\\((6 \\mid 0)\\)", "\\((2 \\mid 2)\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m6)

    ag_2_4_m7 = Aufgabe(
        kennung="ag_2_4_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist die Ungleichung \(-2 \cdot x + 6 > 0\). Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Die Lösungsmenge ist \\(]3; +\\infty[\\).", "\\(x = 3\\) ist eine Lösung.", "Die Lösungsmenge ist \\(]-\\infty; 3[\\).", "\\(x = 5\\) ist eine Lösung.", "\\(x = 0\\) ist eine Lösung."]',
        loesung=r'["Die Lösungsmenge ist \\(]-\\infty; 3[\\).", "\\(x = 0\\) ist eine Lösung."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m7)
    
# --- AG 2.4 | mc_2aus5 mit Bild -------------------------------

    ag_2_4_m8 = Aufgabe(
        kennung="ag_2_4_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Die nachstehende Abbildung zeigt die Lösungsmenge einer linearen Ungleichung in \(x\) auf der Zahlengeraden. Kreuzen Sie die beiden Ungleichungen an, die diese Lösungsmenge haben.",
        bild="ag_2_4_m8.png",
        optionen=r'["\\(x \\leq 4\\)", "\\(x < 4\\)", "\\(-x \\geq -4\\)", "\\(x \\geq 4\\)", "\\(-x \\leq -4\\)"]',
        loesung=r'["\\(x \\leq 4\\)", "\\(-x \\geq -4\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m8)
    
    # --- AG 2.4 | zuordnung ---------------------------------------

    ag_2_4_m9 = Aufgabe(
        kennung="ag_2_4_m9",
        typ="zuordnung",
        aufgabenstellung=r"Ordnen Sie jeder der vier Ungleichungen ihre Lösungsmenge in \(\mathbb{R}\) aus A bis F zu.",
        optionen=r'{"links": ["\\(x - 2 > 0\\)", "\\(x - 2 \\geq 0\\)", "\\(-x + 2 > 0\\)", "\\(-x + 2 \\geq 0\\)"], "rechts": ["\\(]2; +\\infty[\\)", "\\([2; +\\infty[\\)", "\\(]-\\infty; 2[\\)", "\\(]-\\infty; 2]\\)", "\\(]-2; +\\infty[\\)", "\\(]-\\infty; -2]\\)"]}',
        loesung=r'["A", "B", "C", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m9)
    
        # --- AG 2.4 | zahleneingabe -----------------------------------

    ag_2_4_m10 = Aufgabe(
        kennung="ag_2_4_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Ungleichung \(3 \cdot x - 5 \leq 16\). Geben Sie die größte ganze Zahl an, die diese Ungleichung erfüllt.",
        optionen=None,
        loesung="7",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m10)

    ag_2_4_m11 = Aufgabe(
        kennung="ag_2_4_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Ungleichung \(-2 \cdot x + 9 > 1\). Geben Sie die größte ganze Zahl an, die diese Ungleichung erfüllt.",
        optionen=None,
        loesung="3",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m11)
    # ---------------------------------------------------------------
    # AG 2.5 | Maturamodus
    # ---------------------------------------------------------------

    ag_2_5_m1 = Aufgabe(
        kennung="ag_2_5_m1",
        typ="mc_1ausN",
        aufgabenstellung=r"Bei einer Veranstaltung werden insgesamt \(200\) Karten verkauft, davon \(a\) Kinderkarten zu je \(5\) Euro und \(b\) Erwachsenenkarten zu je \(12\) Euro. Der Verkaufserlös beträgt \(1\,700\) Euro. Welches Gleichungssystem dient der Berechnung von \(a\) und \(b\)?",
        optionen=r'["\\(a + b = 1700\\) und \\(5 \\cdot a + 12 \\cdot b = 200\\)", "\\(a + b = 200\\) und \\(5 \\cdot a + 12 \\cdot b = 1700\\)", "\\(a + b = 200\\) und \\(12 \\cdot a + 5 \\cdot b = 1700\\)", "\\(5 \\cdot a + 12 \\cdot b = 200\\) und \\(a + b = 1700\\)", "\\(a + b = 200\\) und \\(17 \\cdot (a + b) = 1700\\)"]',
        loesung=r"\(a + b = 200\) und \(5 \cdot a + 12 \cdot b = 1700\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m1)

    ag_2_5_m2 = Aufgabe(
        kennung="ag_2_5_m2",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist das Gleichungssystem \(\text{I}: x + y = 10\) und \(\text{II}: 2 \cdot x - y = 2\). Kreuzen Sie die Lösungsmenge dieses Gleichungssystems an.",
        optionen=r'["\\(L = \\{(6 \\mid 4)\\}\\)", "\\(L = \\{(2 \\mid 8)\\}\\)", "\\(L = \\{(8 \\mid 2)\\}\\)", "\\(L = \\{(4 \\mid 6)\\}\\)", "\\(L = \\{(5 \\mid 5)\\}\\)"]',
        loesung=r"\(L = \{(4 \mid 6)\}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m2)

    ag_2_5_m3 = Aufgabe(
        kennung="ag_2_5_m3",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben ist ein Gleichungssystem in \(x\) und \(y\) mit \(a, c \in \mathbb{R}\): \(\text{I}: 2 \cdot x - y = 3\) und \(\text{II}: a \cdot x + 2 \cdot y = c\). Für welche Werte von \(a\) und \(c\) hat dieses Gleichungssystem keine Lösung?",
        optionen=r'["\\(a = -4\\) und \\(c = 0\\)", "\\(a = -4\\) und \\(c = -6\\)", "\\(a = 4\\) und \\(c = 0\\)", "\\(a = 2\\) und \\(c = 3\\)", "\\(a = 0\\) und \\(c = -6\\)"]',
        loesung=r"\(a = -4\) und \(c = 0\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m3)

    ag_2_5_m4 = Aufgabe(
        kennung="ag_2_5_m4",
        typ="mc_1ausN",
        aufgabenstellung=r"Ein lineares Gleichungssystem in zwei Variablen hat unendlich viele Lösungen. Was gilt in diesem Fall für die beiden zugehörigen Geraden?",
        optionen=r'["Die beiden Geraden sind parallel und voneinander verschieden.", "Die beiden Geraden schneiden einander in genau einem Punkt.", "Die beiden Geraden sind identisch.", "Die beiden Geraden stehen normal aufeinander.", "Die beiden Geraden schneiden einander in genau zwei Punkten."]',
        loesung="Die beiden Geraden sind identisch.",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m4)

    ag_2_5_m5 = Aufgabe(
        kennung="ag_2_5_m5",
        typ="mc_1ausN",
        aufgabenstellung=r"Aus zwei Futtersorten soll eine Mischung von \(100\) kg mit einem Proteinanteil von \(20\ \%\) hergestellt werden. Sorte A hat einen Proteinanteil von \(12\ \%\), Sorte B einen von \(30\ \%\). Es werden \(a\) kg der Sorte A mit \(b\) kg der Sorte B gemischt. Welches Gleichungssystem dient der Berechnung von \(a\) und \(b\)?",
        optionen=r'["\\(a + b = 100\\) und \\(0{,}12 \\cdot a + 0{,}30 \\cdot b = 0{,}20\\)", "\\(a + b = 20\\) und \\(0{,}12 \\cdot a + 0{,}30 \\cdot b = 100\\)", "\\(a + b = 100\\) und \\(12 \\cdot a + 30 \\cdot b = 20\\)", "\\(a + b = 100\\) und \\(0{,}30 \\cdot a + 0{,}12 \\cdot b = 20\\)", "\\(a + b = 100\\) und \\(0{,}12 \\cdot a + 0{,}30 \\cdot b = 20\\)"]',
        loesung=r"\(a + b = 100\) und \(0{,}12 \cdot a + 0{,}30 \cdot b = 20\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    
    db.session.add(ag_2_5_m5)
    
    # --- AG 2.5 | mc_2aus5 ----------------------------------------

    ag_2_5_m6 = Aufgabe(
        kennung="ag_2_5_m6",
        typ="mc_2aus5",
        aufgabenstellung=r"Kreuzen Sie die beiden Gleichungssysteme an, die keine Lösung in \(\mathbb{R}^2\) haben.",
        optionen=r'["\\(\\text{I}: x + y = 4\\), \\(\\text{II}: x + y = 6\\)", "\\(\\text{I}: x + y = 4\\), \\(\\text{II}: x - y = 0\\)", "\\(\\text{I}: 2 \\cdot x + y = 3\\), \\(\\text{II}: 4 \\cdot x + 2 \\cdot y = 6\\)", "\\(\\text{I}: 2 \\cdot x + y = 3\\), \\(\\text{II}: 4 \\cdot x + 2 \\cdot y = 10\\)", "\\(\\text{I}: x = 1\\), \\(\\text{II}: y = 2\\)"]',
        loesung=r'["\\(\\text{I}: x + y = 4\\), \\(\\text{II}: x + y = 6\\)", "\\(\\text{I}: 2 \\cdot x + y = 3\\), \\(\\text{II}: 4 \\cdot x + 2 \\cdot y = 10\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m6)

    ag_2_5_m7 = Aufgabe(
        kennung="ag_2_5_m7",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist das Gleichungssystem \(\text{I}: 3 \cdot x + y = 6\) und \(\text{II}: 6 \cdot x + 2 \cdot y = 12\). Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Das Gleichungssystem hat genau eine Lösung.", "Das Gleichungssystem hat unendlich viele Lösungen.", "Die beiden Geraden sind parallel und voneinander verschieden.", "Die beiden Geraden sind identisch.", "Das Gleichungssystem hat keine Lösung."]',
        loesung=r'["Das Gleichungssystem hat unendlich viele Lösungen.", "Die beiden Geraden sind identisch."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m7)
    
# --- AG 2.5 | mc_2aus5 mit Bild -------------------------------

    ag_2_5_m8 = Aufgabe(
        kennung="ag_2_5_m8",
        typ="mc_2aus5",
        aufgabenstellung=r"Die nachstehende Abbildung zeigt die Graphen der beiden Geraden \(g\) und \(h\), die zu einem linearen Gleichungssystem in zwei Variablen gehören. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        bild="ag_2_5_m8.png",
        optionen=r'["Das Gleichungssystem hat genau eine Lösung.", "Das Gleichungssystem hat keine Lösung.", "Die Lösung ist \\((2 \\mid 3)\\).", "Die beiden Geraden sind parallel.", "Die Lösung ist \\((3 \\mid 2)\\)."]',
        loesung=r'["Das Gleichungssystem hat genau eine Lösung.", "Die Lösung ist \\((2 \\mid 3)\\)."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m8)
    
    # --- AG 2.5 | zuordnung ---------------------------------------

    ag_2_5_m9 = Aufgabe(
        kennung="ag_2_5_m9",
        typ="zuordnung",
        aufgabenstellung=r"Ordnen Sie jedem der vier Gleichungssysteme in \(x\) und \(y\) die zutreffende Aussage über seine Lösungen aus A bis F zu.",
        optionen=r'{"links": ["\\(x + y = 3\\) und \\(x - y = 1\\)", "\\(x + y = 3\\) und \\(x + y = 5\\)", "\\(x + y = 3\\) und \\(2 \\cdot x + 2 \\cdot y = 6\\)", "\\(y = 2\\) und \\(x = 1\\)"], "rechts": ["genau eine Lösung, nämlich \\((2 \\mid 1)\\)", "keine Lösung", "unendlich viele Lösungen", "genau eine Lösung, nämlich \\((1 \\mid 2)\\)", "genau eine Lösung, nämlich \\((3 \\mid 0)\\)", "genau zwei Lösungen"]}',
        loesung=r'["A", "B", "C", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m9)
    
        # --- AG 2.5 | zahleneingabe -----------------------------------

    ag_2_5_m10 = Aufgabe(
        kennung="ag_2_5_m10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist das Gleichungssystem \(\text{I}: 2 \cdot x + y = 11\) und \(\text{II}: x - y = 1\). Berechnen Sie den Wert von \(x\).",
        optionen=None,
        loesung="4",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m10)

    ag_2_5_m11 = Aufgabe(
        kennung="ag_2_5_m11",
        typ="zahleneingabe",
        aufgabenstellung=r"Bei einer Veranstaltung werden insgesamt \(150\) Karten verkauft: Kinderkarten zu je \(6\) Euro und Erwachsenenkarten zu je \(14\) Euro. Der Verkaufserlös beträgt \(1\,500\) Euro. Berechnen Sie die Anzahl der verkauften Kinderkarten.",
        optionen=None,
        loesung="75",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m11)
    
    
    
    
    
    db.session.commit()
    print("Aufgaben erfolgreich in die Datenbank eingefügt.")