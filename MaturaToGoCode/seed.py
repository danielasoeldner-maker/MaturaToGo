
from app import app, db, Bereich, Grundkompetenz, Aufgabe, Lernstand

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



    # ===============================================================
    # AG 1.1 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_1_1_o1 = Aufgabe(
        kennung="ag_1_1_o1",
        typ="zuordnung",
        aufgabenstellung="Gegeben sind vier Eigenschaften von Zahlen sowie sechs Zahlen. Ordnen Sie den vier Eigenschaften von Zahlen jeweils die Zahl mit dieser Eigenschaft aus A bis F zu.",
        optionen=r'{"links": ["negative ganze Zahl", "negative irrationale Zahl", "positive ganze Zahl", "positive irrationale Zahl"], "rechts": ["\\(2 - \\sqrt{10}\\)", "\\(10^{-2}\\)", "\\(-\\sqrt{10}^2\\)", "\\(2 : (-10)\\)", "\\(\\sqrt{10} : 2\\)", "\\(\\left(-\\sqrt{10}\\right)^2\\)"]}',
        loesung=r'["C", "A", "F", "E"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o1)

    ag_1_1_o2 = Aufgabe(
        kennung="ag_1_1_o2",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben sind folgende Zahlen: \(-\frac{1}{2}\); \(\frac{\pi}{5}\); \(3{,}\dot{5}\); \(\sqrt{3}\); \(\sqrt{-1}\). Kreuzen Sie die beiden rationalen Zahlen an.",
        optionen=r'["\\(-\\frac{1}{2}\\)", "\\(\\frac{\\pi}{5}\\)", "\\(3{,}\\dot{5}\\)", "\\(\\sqrt{3}\\)", "\\(\\sqrt{-1}\\)"]',
        loesung=r'["\\(-\\frac{1}{2}\\)", "\\(3{,}\\dot{5}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o2)

    ag_1_1_o3 = Aufgabe(
        kennung="ag_1_1_o3",
        typ="mc_2aus5",
        aufgabenstellung=r"Für zwei ganze Zahlen \(a\), \(b\) mit \(a < 0\) und \(b < 0\) gilt: \(b = 2 \cdot a\). Welche der nachstehenden Berechnungen haben stets eine natürliche Zahl als Ergebnis? Kreuzen Sie die beiden zutreffenden Berechnungen an!",
        optionen=r'["\\(a + b\\)", "\\(b : a\\)", "\\(a : b\\)", "\\(a \\cdot b\\)", "\\(b - a\\)"]',
        loesung=r'["\\(b : a\\)", "\\(a \\cdot b\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o3)

    ag_1_1_o4 = Aufgabe(
        kennung="ag_1_1_o4",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben sind zwei natürliche Zahlen \(a\) und \(b\), wobei gilt: \(b \neq 0\). Kreuzen Sie die beiden Ausdrücke an, die auf jeden Fall eine natürliche Zahl als Ergebnis liefern.",
        optionen=r'["\\(a + b\\)", "\\(a - b\\)", "\\(\\frac{a}{b}\\)", "\\(a \\cdot b\\)", "\\(\\sqrt[b]{b}\\)"]',
        loesung=r'["\\(a + b\\)", "\\(a \\cdot b\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o4)

    ag_1_1_o5 = Aufgabe(
        kennung="ag_1_1_o5",
        typ="mc_2aus5",
        aufgabenstellung=r"Für die von null verschiedenen ganzen Zahlen \(a\) und \(b\) gilt: \(a = -4 \cdot b\). Kreuzen Sie die beiden Terme an, die in jedem Fall eine natürliche Zahl ergeben.",
        optionen=r'["\\(a - b\\)", "\\(\\sqrt{-\\frac{a}{b}}\\)", "\\(a + b\\)", "\\(\\left(-a - b\\right)^2\\)", "\\(a \\cdot b\\)"]',
        loesung=r'["\\(\\sqrt{-\\frac{a}{b}}\\)", "\\(\\left(-a - b\\right)^2\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o5)

    ag_1_1_o6 = Aufgabe(
        kennung="ag_1_1_o6",
        typ="mc_2aus5",
        aufgabenstellung=r"Die Menge \(A = \{x \in \mathbb{N} \mid 1 < x < 8\}\) ist eine Teilmenge der natürlichen Zahlen und die Menge \(B = \{x \in \mathbb{Q} \mid 1 < x < 8\}\) ist eine Teilmenge der rationalen Zahlen. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Beide Mengen \\(A\\) und \\(B\\) enthalten rationale Zahlen.", "Die Menge \\(B\\) ist eine Teilmenge der Menge \\(A\\).", "Die zwei Mengen \\(A\\) und \\(B\\) enthalten gleich viele Zahlen.", "Die Menge \\(A\\) enthält genau 6 Zahlen, die auch in der Menge \\(B\\) enthalten sind.", "Beide Mengen \\(A\\) und \\(B\\) enthalten Zahlen, die größer als 7 sind."]',
        loesung=r'["Beide Mengen \\(A\\) und \\(B\\) enthalten rationale Zahlen.", "Die Menge \\(A\\) enthält genau 6 Zahlen, die auch in der Menge \\(B\\) enthalten sind."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o6)

    ag_1_1_o7 = Aufgabe(
        kennung="ag_1_1_o7",
        typ="lueckentext",
        aufgabenstellung=r"Gegeben sind zwei natürliche Zahlen, \(a\) und \(b\), mit \(b > a\). Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen des jeweils zutreffenden Satzteils so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "In jedem Fall ist \\(a - b\\) eine [[1]] und \\(b - a\\) eine [[2]].", "luecken": [["natürliche Zahl", "rationale, aber keine natürliche Zahl", "rationale, aber keine ganze Zahl"], ["natürliche Zahl", "ganze, aber keine natürliche Zahl", "rationale, aber keine natürliche Zahl"]]}',
        loesung=r'["rationale, aber keine natürliche Zahl", "natürliche Zahl"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o7)

    ag_1_1_o8 = Aufgabe(
        kennung="ag_1_1_o8",
        typ="mc_2aus5",
        aufgabenstellung="Gegeben sind Aussagen zu Zahlen. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Die Zahl \\(-\\frac{1}{3}\\) liegt in \\(\\mathbb{Z}\\), aber nicht in \\(\\mathbb{N}\\).", "Die Zahl \\(\\sqrt{-4}\\) liegt in \\(\\mathbb{C}\\).", "Die Zahl \\(0{,}\\dot{9}\\) liegt in \\(\\mathbb{R}\\), aber nicht in \\(\\mathbb{Q}\\).", "Die Zahl \\(\\pi\\) liegt in \\(\\mathbb{R}\\).", "Die Zahl \\(-\\sqrt{7}\\) liegt nicht in \\(\\mathbb{R}\\)."]',
        loesung=r'["Die Zahl \\(\\sqrt{-4}\\) liegt in \\(\\mathbb{C}\\).", "Die Zahl \\(\\pi\\) liegt in \\(\\mathbb{R}\\)."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o8)

    ag_1_1_o9 = Aufgabe(
        kennung="ag_1_1_o9",
        typ="mc_2aus5",
        aufgabenstellung="Gegeben sind fünf Aussagen zu Zahlen und Zahlenmengen. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["\\(\\sqrt{\\frac{9}{2}}\\) ist eine rationale Zahl.", "\\(-\\sqrt{100}\\) ist eine ganze Zahl.", "\\(\\sqrt{15}\\) ist eine endliche, nichtperiodische Dezimalzahl.", "Jede rationale Zahl ist auch eine reelle Zahl.", "\\(\\sqrt{-4}\\) ist eine reelle Zahl."]',
        loesung=r'["\\(-\\sqrt{100}\\) ist eine ganze Zahl.", "Jede rationale Zahl ist auch eine reelle Zahl."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o9)

    ag_1_1_o10 = Aufgabe(
        kennung="ag_1_1_o10",
        typ="mc_2aus5",
        aufgabenstellung="Nachstehend sind Aussagen über Zahlen und Zahlenmengen angeführt. Kreuzen Sie die beiden zutreffenden Aussagen an!",
        optionen=r'["Es gibt mindestens eine Zahl, die in \\(\\mathbb{N}\\) enthalten ist, nicht aber in \\(\\mathbb{Z}\\).", "\\(-\\sqrt{9}\\) ist eine irrationale Zahl.", "Die Zahl 3 ist ein Element der Menge \\(\\mathbb{Q}\\).", "\\(\\sqrt{-2}\\) ist in \\(\\mathbb{C}\\) enthalten, nicht aber in \\(\\mathbb{R}\\).", "Die periodische Zahl \\(1{,}\\dot{5}\\) ist in \\(\\mathbb{R}\\) enthalten, nicht aber in \\(\\mathbb{Q}\\)."]',
        loesung=r'["Die Zahl 3 ist ein Element der Menge \\(\\mathbb{Q}\\).", "\\(\\sqrt{-2}\\) ist in \\(\\mathbb{C}\\) enthalten, nicht aber in \\(\\mathbb{R}\\)."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o10)

    ag_1_1_o11 = Aufgabe(
        kennung="ag_1_1_o11",
        typ="mc_2aus5",
        aufgabenstellung="Gegeben sind fünf Aussagen zu Zahlen und Zahlenmengen. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["\\(\\sqrt{\\frac{9}{2}}\\) ist eine rationale Zahl.", "\\(-\\sqrt{100}\\) ist eine ganze Zahl.", "\\(\\sqrt{15}\\) hat eine endliche Dezimaldarstellung.", "\\(\\sqrt{2}\\) ist eine rationale Zahl.", "\\(-4\\) ist kein Quadrat einer reellen Zahl."]',
        loesung=r'["\\(-\\sqrt{100}\\) ist eine ganze Zahl.", "\\(-4\\) ist kein Quadrat einer reellen Zahl."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o11)

    ag_1_1_o12 = Aufgabe(
        kennung="ag_1_1_o12",
        typ="mc_2aus5",
        aufgabenstellung=r"Für Zahlen gibt es verschiedene Darstellungsmöglichkeiten. So ist etwa \(\frac{1}{2} = 0{,}5\) als endliche Dezimalzahl oder \(\frac{1}{6} = 0{,}1\dot{6}\) als periodische Dezimalzahl darstellbar. Unten stehend sind Aussagen zu Darstellungsmöglichkeiten verschiedener Zahlen gegeben. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Jede rationale Zahl lässt sich als endliche Dezimalzahl oder als periodische Dezimalzahl darstellen.", "Jede reelle Zahl kann als Bruch zweier ganzer Zahlen dargestellt werden.", "Jeder Bruch zweier ganzer Zahlen kann als endliche Dezimalzahl dargestellt werden.", "Es gibt rationale Zahlen, die man nicht als Bruch zweier ganzer Zahlen darstellen kann.", "Es gibt Quadratwurzeln natürlicher Zahlen, die nicht als Bruch zweier ganzer Zahlen dargestellt werden können."]',
        loesung=r'["Jede rationale Zahl lässt sich als endliche Dezimalzahl oder als periodische Dezimalzahl darstellen.", "Es gibt Quadratwurzeln natürlicher Zahlen, die nicht als Bruch zweier ganzer Zahlen dargestellt werden können."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o12)

    ag_1_1_o13 = Aufgabe(
        kennung="ag_1_1_o13",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben sind die Mengen \(A = \{x \in \mathbb{R} \mid -1 < x < 0\}\) und \(B = \{y \in \mathbb{Q} \mid -1 < y < 0\}\). Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["\\(A\\) und \\(B\\) enthalten jeweils ganze Zahlen.", "Die Summe zweier Elemente aus \\(B\\) liegt in jedem Fall in \\(A\\).", "Jedes Element von \\(B\\) ist auch Element von \\(A\\).", "Das Produkt zweier Elemente aus \\(B\\) liegt in jedem Fall in \\(A\\).", "\\(A\\) und \\(B\\) sind jeweils eine Teilmenge der komplexen Zahlen."]',
        loesung=r'["Jedes Element von \\(B\\) ist auch Element von \\(A\\).", "\\(A\\) und \\(B\\) sind jeweils eine Teilmenge der komplexen Zahlen."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o13)

    ag_1_1_o14 = Aufgabe(
        kennung="ag_1_1_o14",
        typ="mc_2aus5",
        aufgabenstellung="Nachstehend sind Aussagen über Zahlenmengen angeführt. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Die Menge der ganzen Zahlen ist eine Teilmenge der Menge der natürlichen Zahlen.", "Die Menge der rationalen Zahlen enthält alle ganzen Zahlen.", "Die Menge der rationalen Zahlen enthält alle reellen Zahlen.", "Die Menge der komplexen Zahlen ist eine Teilmenge der Menge der reellen Zahlen.", "Alle irrationalen Zahlen sind in der Menge der reellen Zahlen enthalten."]',
        loesung=r'["Die Menge der rationalen Zahlen enthält alle ganzen Zahlen.", "Alle irrationalen Zahlen sind in der Menge der reellen Zahlen enthalten."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o14)

    ag_1_1_o15 = Aufgabe(
        kennung="ag_1_1_o15",
        typ="zuordnung",
        aufgabenstellung="Im Folgenden sind vier Zahlenmengen und sechs Zahlen angegeben. Ordnen Sie den vier Zahlenmengen jeweils diejenige Zahl aus A bis F zu, die in dieser Zahlenmenge enthalten ist.",
        optionen=r'{"links": ["\\(\\mathbb{N}\\)", "\\(\\mathbb{Z} \\setminus \\mathbb{N}\\)", "\\(\\mathbb{Q} \\setminus \\mathbb{Z}\\)", "\\(\\mathbb{C} \\setminus \\mathbb{R}\\)"], "rechts": ["\\(\\sqrt{7}\\)", "\\(\\frac{\\pi}{4}\\)", "\\(\\frac{20}{5}\\)", "\\(-\\sqrt{169}\\)", "\\(2 \\cdot i\\)", "\\(1{,}\\dot{4}\\)"]}',
        loesung=r'["C", "D", "F", "E"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o15)

    ag_1_1_o16 = Aufgabe(
        kennung="ag_1_1_o16",
        typ="mc_2aus5",
        aufgabenstellung=r"Untenstehend werden Aussagen über Zahlen aus den Zahlenmengen \(\mathbb{N}\), \(\mathbb{Z}\), \(\mathbb{Q}\), \(\mathbb{R}\) und \(\mathbb{C}\) getroffen. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Jede reelle Zahl ist eine rationale Zahl.", "Jede natürliche Zahl ist eine rationale Zahl.", "Jede ganze Zahl ist eine reelle Zahl.", "Jede rationale Zahl ist eine ganze Zahl.", "Jede komplexe Zahl ist eine reelle Zahl."]',
        loesung=r'["Jede natürliche Zahl ist eine rationale Zahl.", "Jede ganze Zahl ist eine reelle Zahl."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o16)

    ag_1_1_o17 = Aufgabe(
        kennung="ag_1_1_o17",
        typ="mc_2aus5",
        aufgabenstellung=r"Nachstehend sind Aussagen über Zahlen aus den Mengen \(\mathbb{Z}\), \(\mathbb{Q}\), \(\mathbb{R}\) und \(\mathbb{C}\) angeführt. Kreuzen Sie die beiden zutreffenden Aussagen an!",
        optionen=r'["Irrationale Zahlen lassen sich in der Form \\(\\frac{a}{b}\\) mit \\(a, b \\in \\mathbb{Z}\\) und \\(b \\neq 0\\) darstellen.", "Jede rationale Zahl kann in endlicher oder periodischer Dezimalschreibweise geschrieben werden.", "Jede Bruchzahl ist eine komplexe Zahl.", "Die Menge der rationalen Zahlen besteht ausschließlich aus positiven Bruchzahlen.", "Jede reelle Zahl ist auch eine rationale Zahl."]',
        loesung=r'["Jede rationale Zahl kann in endlicher oder periodischer Dezimalschreibweise geschrieben werden.", "Jede Bruchzahl ist eine komplexe Zahl."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o17)

    ag_1_1_o18 = Aufgabe(
        kennung="ag_1_1_o18",
        typ="mc_2aus5",
        aufgabenstellung="Zwischen Zahlenmengen bestehen bestimmte Beziehungen. Kreuzen Sie die beiden wahren Aussagen an.",
        optionen=r'["\\(\\mathbb{Z}^+ \\subseteq \\mathbb{N}\\)", "\\(\\mathbb{C} \\subseteq \\mathbb{Z}\\)", "\\(\\mathbb{N} \\subseteq \\mathbb{R}^-\\)", "\\(\\mathbb{R}^+ \\subseteq \\mathbb{Q}\\)", "\\(\\mathbb{Q} \\subseteq \\mathbb{C}\\)"]',
        loesung=r'["\\(\\mathbb{Z}^+ \\subseteq \\mathbb{N}\\)", "\\(\\mathbb{Q} \\subseteq \\mathbb{C}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_o18)


    # ===============================================================
    # AG 1.2 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_1_2_o1 = Aufgabe(
        kennung="ag_1_2_o1",
        typ="mc_1ausN",
        aufgabenstellung=r"Gegeben sind sechs Terme über der Grundmenge \(\mathbb{R}\). Für einen dieser Terme ist die Menge \(D = \mathbb{R} \setminus \{1\}\) die größtmögliche Definitionsmenge. Kreuzen Sie den zutreffenden Term an.",
        optionen=r'["\\(\\frac{1}{x + 1}\\)", "\\(\\sqrt{x^{-1}}\\)", "\\(\\sqrt{x - 1}\\)", "\\(\\frac{1}{x - 1}\\)", "\\(x - 1\\)", "\\(\\frac{1}{x}\\)"]',
        loesung=r"\(\frac{1}{x - 1}\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o1)

    ag_1_2_o2 = Aufgabe(
        kennung="ag_1_2_o2",
        typ="zuordnung",
        aufgabenstellung=r"Gegeben sind vier Terme über der Grundmenge \(\mathbb{R}\). Ordnen Sie diesen vier Termen jeweils die größtmögliche Definitionsmenge aus A bis F zu.",
        optionen=r'{"links": ["\\(\\sqrt{x} - 1\\)", "\\(\\sqrt{x - 1}\\)", "\\(\\frac{x}{x - 1}\\)", "\\(\\frac{x}{-x - 1}\\)"], "rechts": ["\\(\\mathbb{R} \\setminus \\{-1\\}\\)", "\\([-1; \\infty)\\)", "\\(\\mathbb{R} \\setminus \\{0\\}\\)", "\\([0; \\infty)\\)", "\\(\\mathbb{R} \\setminus \\{1\\}\\)", "\\([1; \\infty)\\)"]}',
        loesung=r'["D", "F", "E", "A"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o2)

    ag_1_2_o3 = Aufgabe(
        kennung="ag_1_2_o3",
        typ="zuordnung",
        aufgabenstellung=r"Es sind vier Terme und sechs Mengen (A bis F) gegeben. Ordnen Sie den vier Termen jeweils die entsprechende größtmögliche Definitionsmenge \(D_A\), \(D_B\), …, \(D_F\) in der Menge der reellen Zahlen zu!",
        optionen=r'{"links": ["\\(\\ln(x + 1)\\)", "\\(\\sqrt{1 - x}\\)", "\\(\\frac{2 \\cdot x}{x \\cdot (x + 1)^2}\\)", "\\(\\frac{2 \\cdot x}{x^2 + 1}\\)"], "rechts": ["\\(D_A = \\mathbb{R}\\)", "\\(D_B = (1; \\infty)\\)", "\\(D_C = (-1; \\infty)\\)", "\\(D_D = \\mathbb{R} \\setminus \\{-1; 0\\}\\)", "\\(D_E = (-\\infty; 1)\\)", "\\(D_F = (-\\infty; 1]\\)"]}',
        loesung=r'["C", "F", "D", "A"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o3)

    ag_1_2_o4 = Aufgabe(
        kennung="ag_1_2_o4",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben sind fünf Gleichungen in der Unbekannten \(x\). Kreuzen Sie die beiden Gleichungen an, die keine reelle Lösung haben.",
        optionen=r'["\\(2 \\cdot x = 2 \\cdot x + 1\\)", "\\(x = 2 \\cdot x\\)", "\\(x^2 + 1 = 0\\)", "\\(x^2 = -x\\)", "\\(x^3 = -1\\)"]',
        loesung=r'["\\(2 \\cdot x = 2 \\cdot x + 1\\)", "\\(x^2 + 1 = 0\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o4)

    ag_1_2_o5 = Aufgabe(
        kennung="ag_1_2_o5",
        typ="mc_1ausN",
        aufgabenstellung=r"Nachstehend ist eine Gleichung in \(x \in \mathbb{R}\) gegeben: \(\sqrt{2 \cdot x - 6} = a\) mit \(a \in \mathbb{R}_0^+\). Kreuzen Sie dasjenige Intervall an, das für alle Werte von \(a \in \mathbb{R}_0^+\) die Lösung der gegebenen Gleichung enthält.",
        optionen=r'["\\((-\\infty; -3]\\)", "\\([3; \\infty)\\)", "\\([-3; 0)\\)", "\\([0; 3)\\)", "\\([-6; -3)\\)", "\\([3; 6]\\)"]',
        loesung=r"\([3; \infty)\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o5)

    ag_1_2_o6 = Aufgabe(
        kennung="ag_1_2_o6",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist der Term \(x^{\frac{5}{3}}\) mit \(x > 0\). Welche der nachstehend angeführten Terme sind zum gegebenen Term \(x^{\frac{5}{3}}\) äquivalent? Kreuzen Sie die beiden zutreffenden Terme an!",
        optionen=r'["\\(\\frac{1}{x^{\\frac{5}{3}}}\\)", "\\(\\sqrt[3]{x^5}\\)", "\\(x^{-\\frac{3}{5}}\\)", "\\(\\sqrt[5]{x^3}\\)", "\\(x \\cdot \\sqrt[3]{x^2}\\)"]',
        loesung=r'["\\(\\sqrt[3]{x^5}\\)", "\\(x \\cdot \\sqrt[3]{x^2}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o6)

    ag_1_2_o7 = Aufgabe(
        kennung="ag_1_2_o7",
        typ="mc_2aus5",
        aufgabenstellung="Nachstehend sind Aussagen über rationale Zahlen gegeben. Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Für alle rationalen Zahlen \\(a\\) und \\(b\\) gilt: \\(a + b \\geq 0\\).", "Zu jeder rationalen Zahl \\(a\\) gibt es eine rationale Zahl \\(b\\) so, dass gilt: \\(a + b = 0\\).", "Es gibt rationale Zahlen \\(a\\) und \\(b\\) mit \\(a \\cdot b < b\\).", "Wenn von den beiden rationalen Zahlen \\(a\\) und \\(b\\), \\(b \\neq 0\\), genau eine positiv ist, dann ist der Quotient \\(\\frac{a}{b}\\) auf jeden Fall positiv.", "Wenn von den beiden rationalen Zahlen \\(a\\) und \\(b\\) mindestens eine negativ ist, dann ist das Produkt \\(a \\cdot b\\) auf jeden Fall negativ."]',
        loesung=r'["Zu jeder rationalen Zahl \\(a\\) gibt es eine rationale Zahl \\(b\\) so, dass gilt: \\(a + b = 0\\).", "Es gibt rationale Zahlen \\(a\\) und \\(b\\) mit \\(a \\cdot b < b\\)."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o7)

    ag_1_2_o8 = Aufgabe(
        kennung="ag_1_2_o8",
        typ="mc_2aus5",
        aufgabenstellung=r"Für \(a, b \in \mathbb{R}\) gilt der Zusammenhang \(a \cdot b = 1\). Zwei der fünf nachstehenden Aussagen treffen in jedem Fall zu. Kreuzen Sie die beiden zutreffenden Aussagen an!",
        optionen=r'["Wenn \\(a\\) kleiner als null ist, dann ist auch \\(b\\) kleiner als null.", "Die Vorzeichen von \\(a\\) und \\(b\\) können unterschiedlich sein.", "Für jedes \\(n \\in \\mathbb{N}\\) gilt: \\((a - n) \\cdot (b + n) = 1\\).", "Für jedes \\(n \\in \\mathbb{N} \\setminus \\{0\\}\\) gilt: \\((a \\cdot n) \\cdot \\left(\\frac{b}{n}\\right) = 1\\).", "Es gilt: \\(a \\neq b\\)."]',
        loesung=r'["Wenn \\(a\\) kleiner als null ist, dann ist auch \\(b\\) kleiner als null.", "Für jedes \\(n \\in \\mathbb{N} \\setminus \\{0\\}\\) gilt: \\((a \\cdot n) \\cdot \\left(\\frac{b}{n}\\right) = 1\\)."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o8)

    ag_1_2_o9 = Aufgabe(
        kennung="ag_1_2_o9",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist die Gleichung \(\frac{x}{2} - 4 = 3\) in \(x \in \mathbb{R}\). Kreuzen Sie die beiden nachstehenden Gleichungen in \(x \in \mathbb{R}\) an, die zur gegebenen Gleichung äquivalent sind.",
        optionen=r'["\\(x - 4 = 6\\)", "\\(\\frac{x}{2} = -1\\)", "\\(\\frac{x}{2} - 3 = 4\\)", "\\(\\frac{x - 8}{2} = 3\\)", "\\(\\left(\\frac{x}{2} - 4\\right)^2 = 9\\)"]',
        loesung=r'["\\(\\frac{x}{2} - 3 = 4\\)", "\\(\\frac{x - 8}{2} = 3\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_o9)


    # ===============================================================
    # AG 2.1 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_2_1_o1 = Aufgabe(
        kennung="ag_2_1_o1",
        typ="mc_2aus5",
        aufgabenstellung=r"Für die Anzahl \(x\) der in einem Betrieb angestellten Frauen und die Anzahl \(y\) der im selben Betrieb angestellten Männer kann man folgende Aussagen machen: Die Anzahl der in diesem Betrieb angestellten Männer ist um 94 größer als jene der Frauen. Es sind dreimal so viele Männer wie Frauen im Betrieb angestellt. Kreuzen Sie die beiden Gleichungen an, die die oben angeführten Aussagen über die Anzahl der Angestellten mathematisch korrekt wiedergeben!",
        optionen=r'["\\(x - y = 94\\)", "\\(3 \\cdot x = 94\\)", "\\(3 \\cdot x = y\\)", "\\(3 \\cdot y = x\\)", "\\(y - x = 94\\)"]',
        loesung=r'["\\(3 \\cdot x = y\\)", "\\(y - x = 94\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o1)

    ag_2_1_o2 = Aufgabe(
        kennung="ag_2_1_o2",
        typ="mc_1ausN",
        aufgabenstellung=r"Die Variable \(F\) bezeichnet die Anzahl der weiblichen Passagiere in einem Autobus, \(M\) bezeichnet die Anzahl der männlichen Passagiere in diesem Autobus. Zusammen mit dem Lenker (männlich) sind doppelt so viele Männer wie Frauen in diesem Autobus. (Der Lenker wird nicht bei den Passagieren mitgezählt.) Kreuzen Sie diejenige Gleichung an, die den Zusammenhang zwischen der Anzahl der Frauen und der Anzahl der Männer in diesem Autobus richtig beschreibt!",
        optionen=r'["\\(2 \\cdot (M + 1) = F\\)", "\\(M + 1 = 2 \\cdot F\\)", "\\(F = 2 \\cdot M + 1\\)", "\\(F + 1 = 2 \\cdot M\\)", "\\(M - 1 = 2 \\cdot F\\)", "\\(2 \\cdot F = M\\)"]',
        loesung=r"\(M + 1 = 2 \cdot F\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o2)

    ag_2_1_o3 = Aufgabe(
        kennung="ag_2_1_o3",
        typ="zuordnung",
        aufgabenstellung=r"Viele Zusammenhänge können in der Mathematik durch Gleichungen beschrieben werden. Ordnen Sie den vier Beschreibungen eines möglichen Zusammenhangs zweier Zahlen \(a\) und \(b\) mit \(a, b \in \mathbb{R}^+\) jeweils die entsprechende Gleichung (aus A bis F) zu!",
        optionen=r'{"links": ["\\(a\\) ist halb so groß wie \\(b\\).", "\\(b\\) ist 2 % von \\(a\\).", "\\(a\\) ist um 2 % größer als \\(b\\).", "\\(b\\) ist um 2 % kleiner als \\(a\\)."], "rechts": ["\\(2 \\cdot a = b\\)", "\\(2 \\cdot b = a\\)", "\\(a = 1{,}02 \\cdot b\\)", "\\(b = 0{,}02 \\cdot a\\)", "\\(1{,}2 \\cdot b = a\\)", "\\(b = 0{,}98 \\cdot a\\)"]}',
        loesung=r'["A", "D", "C", "F"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o3)
    
    ag_2_1_o4 = Aufgabe(
        kennung="ag_2_1_o4",
        typ="mc_2aus5",
        aufgabenstellung=r"Gegeben ist der Term \(\left(a^4 \cdot b^{-5} \cdot c\right)^{-3}\). Kreuzen Sie die beiden Terme an, die zum gegebenen Term äquivalent sind.",
        optionen=r'["\\(a \\cdot b^{-8} \\cdot c^{-2}\\)", "\\(\\frac{b^{15}}{a^{12} \\cdot c^3}\\)", "\\(\\left(\\frac{b^8 \\cdot c^2}{a}\\right)^{-1}\\)", "\\(\\left(\\frac{a^4 \\cdot c}{b^5}\\right)^{-3}\\)", "\\(a^{-12} \\cdot b^{-8} \\cdot c^{-3}\\)"]',
        loesung=r'["\\(\\frac{b^{15}}{a^{12} \\cdot c^3}\\)", "\\(\\left(\\frac{a^4 \\cdot c}{b^5}\\right)^{-3}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o4)

    ag_2_1_o5 = Aufgabe(
        kennung="ag_2_1_o5",
        typ="mc_1ausN",
        aufgabenstellung=r"Der Preis eines bestimmten Produkts beträgt \(a\) Euro. Dieser Preis wird 2-mal hintereinander jeweils um \(p\ \%\) reduziert. Danach beträgt der Preis dieses Produkts \(b\) Euro. Kreuzen Sie die auf jeden Fall zutreffende Formel zur Berechnung von \(b\) an.",
        optionen=r'["\\(b = a \\cdot \\left(1 - \\frac{p}{100}\\right)^2\\)", "\\(b = a - 2 \\cdot a \\cdot \\frac{p}{100}\\)", "\\(b = a - a \\cdot \\left(1 - \\frac{p}{100}\\right)^2\\)", "\\(b = a - 2 \\cdot a \\cdot p\\)", "\\(b = a \\cdot (1 - p)^2\\)", "\\(b = a - \\left(a \\cdot \\frac{p}{100}\\right)^2\\)"]',
        loesung=r"\(b = a \cdot \left(1 - \frac{p}{100}\right)^2\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o5)

    ag_2_1_o6 = Aufgabe(
        kennung="ag_2_1_o6",
        typ="mc_2aus5",
        aufgabenstellung=r"Die nachstehende Abbildung zeigt ein Trapez. Kreuzen Sie die beiden Formeln an, mit denen der Flächeninhalt \(A\) dieses Trapezes berechnet werden kann.",
        bild="ag_2_1_o6.png",
        optionen=r'["\\(A = \\frac{1}{2} \\cdot (a + c) \\cdot b\\)", "\\(A = b \\cdot c + \\frac{(a - c) \\cdot b}{2}\\)", "\\(A = 0{,}5 \\cdot a \\cdot b - c\\)", "\\(A = 0{,}5 \\cdot a \\cdot b - (a + c) \\cdot b\\)", "\\(A = \\frac{1}{2} \\cdot a \\cdot b + b \\cdot c\\)"]',
        loesung=r'["\\(A = \\frac{1}{2} \\cdot (a + c) \\cdot b\\)", "\\(A = b \\cdot c + \\frac{(a - c) \\cdot b}{2}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o6)

    ag_2_1_o7 = Aufgabe(
        kennung="ag_2_1_o7",
        typ="mc_2aus5",
        aufgabenstellung=r"Nachstehend sind fünf Terme mit \(a \in \mathbb{R}\) und \(a < 0\) gegeben. Kreuzen Sie die beiden Terme an, deren Wert auf jeden Fall positiv ist.",
        optionen=r'["\\(\\frac{a - 1}{a}\\)", "\\(\\frac{1 - 2 \\cdot a}{a}\\)", "\\(\\frac{a}{1 - a}\\)", "\\(a^2 - 1\\)", "\\(-a\\)"]',
        loesung=r'["\\(\\frac{a - 1}{a}\\)", "\\(-a\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o7)

    ag_2_1_o8 = Aufgabe(
        kennung="ag_2_1_o8",
        typ="mc_2aus5",
        aufgabenstellung=r"Ein bestimmter Obsthändler verkauft Äpfel und Marillen. Der Preis für 1 kg Äpfel beträgt \(a\) Euro, der Preis für 1 kg Marillen beträgt \(m\) Euro (\(a, m \in \mathbb{R}^+\)). Es gilt: 1 kg Marillen kostet um 80 % mehr als 1 kg Äpfel. 1 kg Marillen kostet um 1,40 Euro mehr als 1 kg Äpfel. Kreuzen Sie die beiden zutreffenden Gleichungen an.",
        optionen=r'["\\(a \\cdot 0{,}8 = m\\)", "\\(a + 1{,}8 = m\\)", "\\(a = m - 1{,}4\\)", "\\(a = \\frac{m}{1{,}4}\\)", "\\(\\frac{m}{a} = 1{,}8\\)"]',
        loesung=r'["\\(a = m - 1{,}4\\)", "\\(\\frac{m}{a} = 1{,}8\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_o8)
    
    
    # ===============================================================
    # AG 2.2 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_2_2_o1 = Aufgabe(
        kennung="ag_2_2_o1",
        typ="lueckentext",
        aufgabenstellung=r"Gegeben ist die Gleichung \(a \cdot x - 5 = 10\) in \(x \in \mathbb{R}\) mit dem Parameter \(a \in \mathbb{R}\). Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen des jeweils zutreffenden Satzteils so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Wenn [[1]] ist, dann hat die Gleichung [[2]].", "luecken": [["\\(a > 0\\)", "\\(a = 0\\)", "\\(a < 0\\)"], ["keine reelle Lösung", "zwei reelle Lösungen", "unendlich viele Lösungen"]]}',
        loesung=r'["\\(a = 0\\)", "keine reelle Lösung"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_o1)

    ag_2_2_o2 = Aufgabe(
        kennung="ag_2_2_o2",
        typ="mc_2aus5",
        aufgabenstellung=r"Ein Rudel von Löwen besteht aus Männchen und Weibchen. Die Anzahl der Männchen in diesem Rudel wird mit \(m\) bezeichnet, jene der Weibchen mit \(w\). Die beiden nachstehenden Gleichungen enthalten Informationen über dieses Rudel: \(m + w = 21\) und \(4 \cdot m + 1 = w\). Kreuzen Sie die beiden Aussagen an, die auf dieses Rudel zutreffen.",
        optionen=r'["In diesem Rudel sind mehr Männchen als Weibchen.", "Die Anzahl der Weibchen ist mehr als viermal so groß wie die Anzahl der Männchen.", "Die Anzahl der Männchen ist um 1 kleiner als die Anzahl der Weibchen.", "Insgesamt sind mehr als 20 Löwen (Männchen und Weibchen) in diesem Rudel.", "Das Vierfache der Anzahl der Männchen ist um 1 größer als die Anzahl der Weibchen."]',
        loesung=r'["Die Anzahl der Weibchen ist mehr als viermal so groß wie die Anzahl der Männchen.", "Insgesamt sind mehr als 20 Löwen (Männchen und Weibchen) in diesem Rudel."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_o2)

    ag_2_2_o3 = Aufgabe(
        kennung="ag_2_2_o3",
        typ="mc_2aus5",
        aufgabenstellung=r"Die Schule von Alexander und die Schule von Bernhard sind durch eine 13 km lange geradlinige Straße verbunden. An einem bestimmten Tag fahren beide von ihrer jeweiligen Schule aus mit dem Fahrrad entlang dieser Straße einander entgegen. Sie starten zu unterschiedlichen Zeitpunkten und begegnen einander \(t\) Stunden nach der Abfahrt von Alexander. Bis zu ihrer Begegnung gilt: Alexander fährt mit einer durchschnittlichen Geschwindigkeit von 18 km/h, Bernhard fährt mit einer durchschnittlichen Geschwindigkeit von 24 km/h. Im gegebenen Kontext wird die nachstehende Gleichung aufgestellt und gelöst: \(18 \cdot t + 24 \cdot \left(t - \frac{1}{3}\right) = 13\) mit \(t = \frac{1}{2}\). Kreuzen Sie die beiden Aussagen an, die im gegebenen Kontext unter Beachtung der obigen Gleichung und deren Lösung zutreffend sind.",
        optionen=r'["Alexander fährt um 10 Minuten später ab als Bernhard.", "Alexander ist bis zur Begegnung mit Bernhard 30 Minuten unterwegs.", "Bernhard ist bis zur Begegnung mit Alexander 20 Minuten unterwegs.", "Alexander legt bis zur Begegnung mit Bernhard 9 km zurück.", "Bei ihrer Begegnung sind die beiden von Bernhards Schule weiter entfernt als von Alexanders Schule."]',
        loesung=r'["Alexander ist bis zur Begegnung mit Bernhard 30 Minuten unterwegs.", "Alexander legt bis zur Begegnung mit Bernhard 9 km zurück."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_o3)

    ag_2_2_o4 = Aufgabe(
        kennung="ag_2_2_o4",
        typ="mc_2aus5",
        aufgabenstellung=r"An einer bestimmten allgemeinbildenden höheren Schule (AHS) beschließen gegen Ende der 8. Schulstufe \(k\) Schüler/innen, an dieser Schule die Oberstufe zu besuchen. Alle übrigen \(m\) Schüler/innen beschließen, an eine berufsbildende höhere Schule (BHS) zu wechseln. Dabei gilt: Ein Drittel der Schüler/innen dieser 8. Schulstufe wechselt an eine BHS. Die Anzahl derjenigen Schüler/innen, die an dieser Schule die Oberstufe besuchen, ist um 47 größer als die Anzahl derer, die an eine BHS wechseln. Kreuzen Sie die beiden zutreffenden Gleichungen an.",
        optionen=r'["\\(k + m = 3 \\cdot m\\)", "\\(k = 2 \\cdot m - 47\\)", "\\(m = k - 47\\)", "\\(k = 3 \\cdot m\\)", "\\(3 \\cdot k - m = 47\\)"]',
        loesung=r'["\\(k + m = 3 \\cdot m\\)", "\\(m = k - 47\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_o4)
    
    
    # ===============================================================
    # AG 2.3 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_2_3_o1 = Aufgabe(
        kennung="ag_2_3_o1",
        typ="lueckentext",
        aufgabenstellung=r"Eine Gleichung, die man auf die Form \(a \cdot x^2 + b \cdot x + c = 0\) mit \(a, b, c \in \mathbb{R}\) und \(a \neq 0\) umformen kann, nennt man quadratische Gleichung in der Variablen \(x\) mit den Koeffizienten \(a\), \(b\), \(c\). Ergänzen Sie die Textlücken im folgenden Satz durch Ankreuzen der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht!",
        optionen=r'{"text": "Eine quadratische Gleichung der Form \\(a \\cdot x^2 + b \\cdot x + c = 0\\) mit [[1]] hat in jedem Fall [[2]].", "luecken": [["\\(a > 0\\) und \\(c > 0\\)", "\\(a > 0\\) und \\(c < 0\\)", "\\(a < 0\\) und \\(c < 0\\)"], ["zwei verschiedene reelle Lösungen", "genau eine reelle Lösung", "keine reelle Lösung"]]}',
        loesung=r'["\\(a > 0\\) und \\(c < 0\\)", "zwei verschiedene reelle Lösungen"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o1)

    ag_2_3_o2 = Aufgabe(
        kennung="ag_2_3_o2",
        typ="lueckentext",
        aufgabenstellung=r"Die Anzahl der Lösungen der quadratischen Gleichung \(r x^2 + s x + t = 0\) in der Menge der reellen Zahlen hängt von den Koeffizienten \(r\), \(s\) und \(t\) ab. Ergänzen Sie die Textlücken im folgenden Satz durch Ankreuzen der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht!",
        optionen=r'{"text": "Die quadratische Gleichung \\(r x^2 + s x + t = 0\\) hat genau dann für alle \\(r \\neq 0\\); \\(r, s, t \\in \\mathbb{R}\\) [[1]], wenn [[2]] gilt.", "luecken": [["zwei reelle Lösungen", "keine reelle Lösung", "genau eine reelle Lösung"], ["\\(r^2 - 4st > 0\\)", "\\(t^2 = 4rs\\)", "\\(s^2 - 4rt > 0\\)"]]}',
        loesung=r'["zwei reelle Lösungen", "\\(s^2 - 4rt > 0\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o2)

    ag_2_3_o3 = Aufgabe(
        kennung="ag_2_3_o3",
        typ="lueckentext",
        aufgabenstellung=r"Gegeben ist eine quadratische Gleichung der Form \(x^2 + p \cdot x + q = 0\) mit \(p, q \in \mathbb{R}\). Ergänzen Sie die Textlücken im folgenden Satz durch Ankreuzen der jeweils richtigen Satzteile so, dass eine mathematisch korrekte Aussage entsteht!",
        optionen=r'{"text": "Die quadratische Gleichung hat jedenfalls für \\(x\\) [[1]] in \\(\\mathbb{R}\\), wenn [[2]] gilt.", "luecken": [["keine Lösung", "genau eine Lösung", "zwei Lösungen"], ["\\(p \\neq 0\\) und \\(q < 0\\)", "\\(p = q\\)", "\\(p < 0\\) und \\(q > 0\\)"]]}',
        loesung=r'["zwei Lösungen", "\\(p \\neq 0\\) und \\(q < 0\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o3)

    ag_2_3_o4 = Aufgabe(
        kennung="ag_2_3_o4",
        typ="zuordnung",
        aufgabenstellung=r"Gegeben ist die quadratische Gleichung \(x^2 + r \cdot x + s = 0\) in \(x \in \mathbb{R}\) mit \(r, s \in \mathbb{R}\). Ordnen Sie den vier Lösungsfällen jeweils diejenige Aussage über die Parameter \(r\) und \(s\) (aus A bis F) zu, bei der stets der jeweilige Lösungsfall vorliegt.",
        optionen=r'{"links": ["Die quadratische Gleichung hat keine reelle Lösung.", "Die quadratische Gleichung hat nur eine reelle Lösung \\(x = -\\frac{r}{2}\\).", "Die quadratische Gleichung hat die reellen Lösungen \\(x_1 = 0\\) und \\(x_2 = -r\\).", "Die quadratische Gleichung hat die reellen Lösungen \\(x_1 = -\\sqrt{-s}\\) und \\(x_2 = \\sqrt{-s}\\)."], "rechts": ["\\(\\frac{r^2}{4} = s\\)", "\\(\\frac{r^2}{4} - s > 0\\) mit \\(r, s \\neq 0\\)", "\\(r \\in \\mathbb{R}\\), \\(s > 0\\)", "\\(r = 0\\), \\(s < 0\\)", "\\(r \\neq 0\\), \\(s = 0\\)", "\\(r = 0\\), \\(s > 0\\)"]}',
        loesung=r'["F", "A", "E", "D"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o4)

    ag_2_3_o5 = Aufgabe(
        kennung="ag_2_3_o5",
        typ="zuordnung",
        aufgabenstellung="Quadratische Gleichungen können in der Menge der reellen Zahlen keine, genau eine oder zwei verschiedene Lösungen haben. Ordnen Sie jeder Lösungsmenge L die entsprechende quadratische Gleichung in der Menge der reellen Zahlen zu!",
        optionen=r'{"links": ["\\(L = \\{\\}\\)", "\\(L = \\{-4; 4\\}\\)", "\\(L = \\{0; 4\\}\\)", "\\(L = \\{4\\}\\)"], "rechts": ["\\((x + 4)^2 = 0\\)", "\\((x - 4)^2 = 25\\)", "\\(x \\cdot (x - 4) = 0\\)", "\\(-x^2 = 16\\)", "\\(x^2 - 16 = 0\\)", "\\(x^2 - 8x + 16 = 0\\)"]}',
        loesung=r'["D", "E", "C", "F"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o5)

    ag_2_3_o6 = Aufgabe(
        kennung="ag_2_3_o6",
        typ="mc_2aus5",
        aufgabenstellung=r"Unten stehend sind fünf quadratische Gleichungen in der Variablen \(x\) mit \(a, b \in \mathbb{R}^+\) gegeben. Kreuzen Sie die beiden Gleichungen an, die keine reelle Lösung haben.",
        optionen=r'["\\((x + a)^2 = b\\)", "\\(a \\cdot x^2 = b\\)", "\\(a \\cdot x^2 + b = 0\\)", "\\(x^2 + a \\cdot x = b\\)", "\\(x^2 + a = -b\\)"]',
        loesung=r'["\\(a \\cdot x^2 + b = 0\\)", "\\(x^2 + a = -b\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o6)

    ag_2_3_o7 = Aufgabe(
        kennung="ag_2_3_o7",
        typ="mc_1ausN",
        aufgabenstellung=r"Der Graph der Polynomfunktion \(f\) mit \(f(x) = x^2 + p \cdot x + q\) berührt die \(x\)-Achse. Welcher Zusammenhang besteht dabei im Allgemeinen zwischen den Parametern \(p\) und \(q\)? Kreuzen Sie den zutreffenden mathematischen Ausdruck an!",
        optionen=r'["\\(p = q\\)", "\\(-\\frac{p}{2} = q\\)", "\\(-p > 2 \\cdot q\\)", "\\(p^2 > 4 \\cdot q\\)", "\\(\\left(\\frac{p}{2}\\right)^2 = q\\)", "\\(\\frac{p^2}{4} < q\\)"]',
        loesung=r"\(\left(\frac{p}{2}\right)^2 = q\)",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o7)

    ag_2_3_o8 = Aufgabe(
        kennung="ag_2_3_o8",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die quadratische Gleichung \((x - 7)^2 = 3 + c\) mit der Variablen \(x \in \mathbb{R}\) und dem Parameter \(c \in \mathbb{R}\). Geben Sie den Wert des Parameters \(c\) so an, dass diese quadratische Gleichung in \(\mathbb{R}\) genau eine Lösung hat!",
        optionen=None,
        loesung="-3",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o8)

    ag_2_3_o9 = Aufgabe(
        kennung="ag_2_3_o9",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die folgende quadratische Gleichung in der Unbekannten \(x\) über der Grundmenge \(\mathbb{R}\): \(4x^2 - d = 2\) mit \(d \in \mathbb{R}\). Geben Sie denjenigen Wert für \(d \in \mathbb{R}\) an, für den die Gleichung genau eine Lösung hat!",
        optionen=None,
        loesung="-2",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o9)

    ag_2_3_o10 = Aufgabe(
        kennung="ag_2_3_o10",
        typ="zahleneingabe",
        aufgabenstellung=r"Gegeben ist die Gleichung \(a \cdot x^2 + 10 \cdot x + 25 = 0\) mit \(a \in \mathbb{R}\), \(a \neq 0\). Bestimmen Sie jene(n) Wert(e) von \(a\), für welche(n) die Gleichung genau eine reelle Lösung hat!",
        optionen=None,
        loesung="1",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_o10)    
    
    # ===============================================================
    # AG 2.4 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_2_4_o1 = Aufgabe(
        kennung="ag_2_4_o1",
        typ="mc_2aus5",
        aufgabenstellung=r"Aus einer großen Gruppe von Jugendlichen und Erwachsenen soll eine Delegation gebildet werden. Dabei gelten die folgenden drei Vorschriften: 1. Die Delegation soll mindestens 8 Mitglieder umfassen. 2. Die Delegation soll höchstens 12 Mitglieder umfassen. 3. In der Delegation sollen mindestens doppelt so viele Jugendliche wie Erwachsene sein. Zwei der drei Vorschriften sind unten stehend jeweils durch eine Ungleichung beschrieben. Dabei wird die Anzahl der Jugendlichen in dieser Delegation mit \(J\) und die Anzahl der Erwachsenen in dieser Delegation mit \(E\) bezeichnet. Kreuzen Sie die beiden zutreffenden Ungleichungen an.",
        optionen=r'["\\(J + E \\leq 12\\)", "\\(J \\geq 2 \\cdot E\\)", "\\(J + E \\leq 8\\)", "\\(J - 2 \\cdot E < 0\\)", "\\(E \\geq 2 \\cdot J\\)"]',
        loesung=r'["\\(J + E \\leq 12\\)", "\\(J \\geq 2 \\cdot E\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_o1)
    
    
    # ===============================================================
    # AG 2.5 | Originalaufgaben aus dem Aufgabenpool (Typ 1)
    # Quelle: Bundesministerium für Bildung, CC BY 4.0
    # ===============================================================

    ag_2_5_o1 = Aufgabe(
        kennung="ag_2_5_o1",
        typ="lueckentext",
        aufgabenstellung=r"Eine Teilmenge der Lösungsmenge einer linearen Gleichung wird durch die nachstehende Abbildung dargestellt. Die durch die Gleichung beschriebene Gerade \(g\) verläuft durch die Punkte \(P_1\) und \(P_2\), deren Koordinaten jeweils ganzzahlig sind. Die lineare Gleichung und eine zweite lineare Gleichung bilden ein lineares Gleichungssystem. Ergänzen Sie die Textlücken im folgenden Satz durch Ankreuzen der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht!",
        bild="ag_2_5_o1.png",
        optionen=r'{"text": "Hat die zweite lineare Gleichung die Form [[1]], so [[2]].", "luecken": [["\\(2x + y = 1\\)", "\\(x + 2y = 8\\)", "\\(y = 5\\)"], ["hat das Gleichungssystem unendlich viele Lösungen", "ist die Lösungsmenge des Gleichungssystems \\(L = \\{(-2 \\mid 4)\\}\\)", "hat das Gleichungssystem keine Lösung"]]}',
        loesung=r'["\\(x + 2y = 8\\)", "hat das Gleichungssystem keine Lösung"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_o1)

    ag_2_5_o2 = Aufgabe(
        kennung="ag_2_5_o2",
        typ="mc_2aus5",
        aufgabenstellung=r"An einer Projektwoche nehmen insgesamt 25 Schüler/innen teil. Die Anzahl der Mädchen wird mit \(x\) bezeichnet, die Anzahl der Burschen mit \(y\). Die Mädchen werden in 3-Bett-Zimmern untergebracht, die Burschen in 4-Bett-Zimmern, insgesamt stehen 7 Zimmer zur Verfügung. Die Betten aller 7 Zimmer werden belegt, es bleiben keine leeren Betten übrig. Mithilfe eines Gleichungssystems aus zwei der nachstehenden Gleichungen kann die Anzahl der Mädchen und die Anzahl der Burschen berechnet werden. Kreuzen Sie die beiden zutreffenden Gleichungen an!",
        optionen=r'["\\(x + y = 7\\)", "\\(x + y = 25\\)", "\\(3 \\cdot x + 4 \\cdot y = 7\\)", "\\(\\frac{x}{3} + \\frac{y}{4} = 7\\)", "\\(\\frac{x}{3} + \\frac{y}{4} = 25\\)"]',
        loesung=r'["\\(x + y = 25\\)", "\\(\\frac{x}{3} + \\frac{y}{4} = 7\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_o2)

    ag_2_5_o3 = Aufgabe(
        kennung="ag_2_5_o3",
        typ="mc_2aus5",
        aufgabenstellung=r"Für eine Schulsportwoche bucht eine Schule in einem Jugendgästehaus \(x\) Vierbettzimmer und \(y\) Sechsbettzimmer. Alle gebuchten Zimmer werden vollständig belegt. Die Buchung kann durch das nachstehende Gleichungssystem beschrieben werden: \(\text{I}: 4 \cdot x + 6 \cdot y = 56\) und \(\text{II}: x + y = 12\). Kreuzen Sie die beiden zutreffenden Aussagen an.",
        optionen=r'["Es werden genau 4 Vierbettzimmer und genau 6 Sechsbettzimmer gebucht.", "Es werden weniger Vierbettzimmer als Sechsbettzimmer gebucht.", "Es werden genau 12 Zimmer gebucht.", "Es werden Betten für genau 56 Personen gebucht.", "Es werden genau 10 Zimmer gebucht."]',
        loesung=r'["Es werden genau 12 Zimmer gebucht.", "Es werden Betten für genau 56 Personen gebucht."]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_o3)

    ag_2_5_o4 = Aufgabe(
        kennung="ag_2_5_o4",
        typ="zahleneingabe",
        aufgabenstellung=r"Wirkt eine Kraft auf einen ruhenden Körper, so wird dieser Körper in Richtung der Kraft beschleunigt. Für den Betrag der Kraft gilt \(F = m \cdot a\), wobei mit \(m\) die Masse und mit \(a\) die Beschleunigung des Körpers bezeichnet wird (\(F\) in Newton (N), \(m\) in kg, \(a\) in m/s²). Auf eine bestimmte ruhende Kugel wirkt eine Kraft von \(F_1 = 5\) N. Dadurch wird diese Kugel mit \(a_1 = 0{,}625\) m/s² beschleunigt. Auf eine zweite ruhende Kugel gleicher Masse soll eine Kraft \(F_2\) so wirken, dass diese Kugel mit \(a_2 = 0{,}5\) m/s² beschleunigt wird. Berechnen Sie \(F_2\) in N.",
        optionen=None,
        loesung="4",
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_o4)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    













    # ---------------------------------------------------------------
    # AG 1.1 / Maturamodus/erstellt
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
    
    # --- AG 1.1 | lueckentext -------------------------------------

    ag_1_1_m12 = Aufgabe(
        kennung="ag_1_1_m12",
        typ="lueckentext",
        aufgabenstellung="Vervollständigen Sie die nachstehende Aussage durch Ankreuzen der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.",
        optionen=r'{"text": "Die Zahl \\(\\sqrt{81}\\) ist eine [[1]] Zahl, die Zahl \\(\\sqrt{8}\\) ist eine [[2]] Zahl.", "luecken": [["natürliche", "irrationale", "komplexe"], ["rationale", "irrationale", "ganze"]]}',
        loesung=r'["natürliche", "irrationale"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m12)

    ag_1_1_m13 = Aufgabe(
        kennung="ag_1_1_m13",
        typ="lueckentext",
        aufgabenstellung="Vervollständigen Sie die nachstehenden Aussagen durch Ankreuzen der jeweils richtigen Satzteile so, dass korrekte Aussagen entstehen.",
        optionen=r'{"text": "Die Differenz zweier natürlicher Zahlen ist in jedem Fall eine [[1]] Zahl. Der Quotient zweier ganzer Zahlen mit einem Nenner ungleich null ist in jedem Fall eine [[2]] Zahl.", "luecken": [["natürliche", "ganze", "irrationale"], ["ganze", "rationale", "natürliche"]]}',
        loesung=r'["ganze", "rationale"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_1]
    )
    db.session.add(ag_1_1_m13)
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
    
    # --- AG 1.2 | lueckentext -------------------------------------

    ag_1_2_m12 = Aufgabe(
        kennung="ag_1_2_m12",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Der Term \\(\\frac{x + 1}{x - 2}\\) ist für [[1]] nicht definiert, weil an dieser Stelle [[2]].", "luecken": [["\\(x = -1\\)", "\\(x = 2\\)", "\\(x = 0\\)"], ["der Zähler den Wert null annimmt", "der Term negativ wird", "der Nenner den Wert null annimmt"]]}',
        loesung=r'["\\(x = 2\\)", "der Nenner den Wert null annimmt"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m12)

    ag_1_2_m13 = Aufgabe(
        kennung="ag_1_2_m13",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Text durch Ankreuzen der jeweils zutreffenden Satzteile so, dass richtige Aussagen entstehen.",
        optionen=r'{"text": "Multipliziert man beide Seiten einer Gleichung [[1]], so entsteht in jedem Fall eine äquivalente Gleichung. Quadriert man dagegen beide Seiten, so kann [[2]].", "luecken": [["mit \\(0\\)", "mit \\(3\\)", "mit \\(x\\)"], ["die Lösungsmenge unverändert bleiben", "eine Scheinlösung entstehen", "der Grad der Gleichung sinken"]]}',
        loesung=r'["mit \\(3\\)", "eine Scheinlösung entstehen"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_1_2]
    )
    db.session.add(ag_1_2_m13)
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
    
    # --- AG 2.1 | lueckentext -------------------------------------

    ag_2_1_m12 = Aufgabe(
        kennung="ag_2_1_m12",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Text durch Ankreuzen der jeweils zutreffenden Satzteile so, dass richtige Aussagen entstehen.",
        optionen=r'{"text": "Ein Preis \\(p\\) wird um \\(20\\ \\%\\) erhöht. Der neue Preis wird durch den Term [[1]] beschrieben. Wird dieser neue Preis anschließend wieder um \\(20\\ \\%\\) gesenkt, so ist das Ergebnis [[2]] der ursprüngliche Preis \\(p\\).", "luecken": [["\\(0{,}8 \\cdot p\\)", "\\(p + 20\\)", "\\(1{,}2 \\cdot p\\)"], ["kleiner als", "gleich groß wie", "größer als"]]}',
        loesung=r'["\\(1{,}2 \\cdot p\\)", "kleiner als"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m12)

    ag_2_1_m13 = Aufgabe(
        kennung="ag_2_1_m13",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Text durch Ankreuzen der jeweils zutreffenden Satzteile so, dass richtige Aussagen entstehen.",
        optionen=r'{"text": "Für den Flächeninhalt \\(A\\) eines Trapezes gilt \\(A = \\frac{a + c}{2} \\cdot h\\). Löst man diese Formel nach \\(h\\) auf, so erhält man [[1]]. Verdoppelt man \\(h\\) bei gleichbleibenden Werten von \\(a\\) und \\(c\\), so [[2]] der Flächeninhalt.", "luecken": [["\\(h = \\frac{2 \\cdot A}{a + c}\\)", "\\(h = \\frac{A}{2 \\cdot (a + c)}\\)", "\\(h = 2 \\cdot A \\cdot (a + c)\\)"], ["halbiert sich", "verdoppelt sich", "bleibt gleich"]]}',
        loesung=r'["\\(h = \\frac{2 \\cdot A}{a + c}\\)", "verdoppelt sich"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_1]
    )
    db.session.add(ag_2_1_m13)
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
    
        # --- AG 2.2 | lueckentext -------------------------------------

    ag_2_2_m12 = Aufgabe(
        kennung="ag_2_2_m12",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Gegeben ist die Gleichung \\(a \\cdot x + 3 = 3\\) in \\(x \\in \\mathbb{R}\\) mit dem Parameter \\(a \\in \\mathbb{R}\\). Wenn [[1]] ist, dann hat die Gleichung [[2]].", "luecken": [["\\(a > 0\\)", "\\(a = 0\\)", "\\(a < 0\\)"], ["keine Lösung", "genau eine Lösung", "unendlich viele Lösungen"]]}',
        loesung=r'["\\(a = 0\\)", "unendlich viele Lösungen"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m12)

    ag_2_2_m13 = Aufgabe(
        kennung="ag_2_2_m13",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Gegeben ist die Gleichung \\(a \\cdot x = 7\\) in \\(x \\in \\mathbb{R}\\) mit dem Parameter \\(a \\in \\mathbb{R}\\). Wenn [[1]] ist, dann hat die Gleichung [[2]].", "luecken": [["\\(a = 7\\)", "\\(a = 1\\)", "\\(a = 0\\)"], ["keine Lösung", "genau eine Lösung", "unendlich viele Lösungen"]]}',
        loesung=r'["\\(a = 0\\)", "keine Lösung"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_2]
    )
    db.session.add(ag_2_2_m13)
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
    
        # --- AG 2.3 | lueckentext -------------------------------------

    ag_2_3_m12 = Aufgabe(
        kennung="ag_2_3_m12",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Eine quadratische Gleichung der Form \\(a \\cdot x^2 + b \\cdot x + c = 0\\) mit [[1]] hat in jedem Fall [[2]].", "luecken": [["\\(a > 0\\) und \\(c > 0\\)", "\\(a < 0\\) und \\(c > 0\\)", "\\(a < 0\\) und \\(c < 0\\)"], ["genau eine reelle Lösung", "keine reelle Lösung", "zwei verschiedene reelle Lösungen"]]}',
        loesung=r'["\\(a < 0\\) und \\(c > 0\\)", "zwei verschiedene reelle Lösungen"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m12)

    ag_2_3_m13 = Aufgabe(
        kennung="ag_2_3_m13",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Die quadratische Gleichung \\(x^2 + p \\cdot x + q = 0\\) mit \\(p, q \\in \\mathbb{R}\\) hat genau dann [[1]], wenn [[2]] gilt.", "luecken": [["genau eine reelle Lösung", "zwei verschiedene reelle Lösungen", "keine reelle Lösung"], ["\\(p^2 - 4 \\cdot q > 0\\)", "\\(p^2 - 4 \\cdot q < 0\\)", "\\(p^2 - 4 \\cdot q = 0\\)"]]}',
        loesung=r'["genau eine reelle Lösung", "\\(p^2 - 4 \\cdot q = 0\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_3]
    )
    db.session.add(ag_2_3_m13)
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
    
        # --- AG 2.4 | lueckentext -------------------------------------

    ag_2_4_m12 = Aufgabe(
        kennung="ag_2_4_m12",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Text durch Ankreuzen der jeweils zutreffenden Satzteile so, dass richtige Aussagen entstehen.",
        optionen=r'{"text": "Gegeben ist die Ungleichung \\(-4 \\cdot x > 12\\). Dividiert man beide Seiten durch \\(-4\\), so [[1]]. Die Lösungsmenge dieser Ungleichung ist daher [[2]].", "luecken": [["bleibt das Ungleichungszeichen erhalten", "dreht sich das Ungleichungszeichen um", "entfällt das Ungleichungszeichen"], ["\\(]-3; +\\infty[\\)", "\\(]-\\infty; -3]\\)", "\\(]-\\infty; -3[\\)"]]}',
        loesung=r'["dreht sich das Ungleichungszeichen um", "\\(]-\\infty; -3[\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m12)

    ag_2_4_m13 = Aufgabe(
        kennung="ag_2_4_m13",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Gegeben ist die Ungleichung \\(a \\cdot x < 6\\) in \\(x \\in \\mathbb{R}\\) mit dem Parameter \\(a \\in \\mathbb{R}\\). Wenn [[1]] ist, dann ist die Lösungsmenge [[2]].", "luecken": [["\\(a = 0\\)", "\\(a > 0\\)", "\\(a < 0\\)"], ["die leere Menge", "\\(\\mathbb{R}\\)", "\\(]-\\infty; 6[\\)"]]}',
        loesung=r'["\\(a = 0\\)", "\\(\\mathbb{R}\\)"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_4]
    )
    db.session.add(ag_2_4_m13)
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
    
    # --- AG 2.5 | lueckentext -------------------------------------

    ag_2_5_m12 = Aufgabe(
        kennung="ag_2_5_m12",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Ein lineares Gleichungssystem in zwei Variablen hat genau dann [[1]], wenn die beiden zugehörigen Geraden [[2]].", "luecken": [["genau eine Lösung", "unendlich viele Lösungen", "keine Lösung"], ["einander in genau einem Punkt schneiden", "identisch sind", "parallel und voneinander verschieden sind"]]}',
        loesung=r'["keine Lösung", "parallel und voneinander verschieden sind"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m12)

    ag_2_5_m13 = Aufgabe(
        kennung="ag_2_5_m13",
        typ="lueckentext",
        aufgabenstellung="Ergänzen Sie die Textlücken im nachstehenden Satz durch Ankreuzen der jeweils zutreffenden Satzteile so, dass eine richtige Aussage entsteht.",
        optionen=r'{"text": "Gegeben ist das Gleichungssystem \\(\\text{I}: 2 \\cdot x + y = 5\\) und \\(\\text{II}: 4 \\cdot x + 2 \\cdot y = c\\) mit \\(c \\in \\mathbb{R}\\). Wenn [[1]] ist, dann hat dieses Gleichungssystem [[2]].", "luecken": [["\\(c = 5\\)", "\\(c = 10\\)", "\\(c = 0\\)"], ["keine Lösung", "genau eine Lösung", "unendlich viele Lösungen"]]}',
        loesung=r'["\\(c = 10\\)", "unendlich viele Lösungen"]',
        loesungsweg="Platzhalter - Lösungsweg folgt",
        ist_basics=False,
        grundkompetenzen=[ag_2_5]
    )
    db.session.add(ag_2_5_m13)
    

    
    
    db.session.commit()
    print("Aufgaben erfolgreich in die Datenbank eingefügt.")