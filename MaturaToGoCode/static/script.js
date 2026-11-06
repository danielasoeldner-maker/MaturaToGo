const aufgabeDiv = document.querySelector("#aufgabe");

if (aufgabeDiv) {
    const buttons = document.querySelectorAll(".antwort-option");
    const aufgabeId = aufgabeDiv.dataset.aufgabeId;
    const typ = aufgabeDiv.dataset.typ;
    const bestaetigenBtn = document.querySelector("#bestaetigen");
    const weiterBtn = document.querySelector("#weiter");
    const fehlermeldung = document.querySelector("#fehlermeldung");

    // Wie viele Antworten dürfen gewählt werden?
    const maxAuswahl = (typ === "mc_2aus5") ? 2 : 1;

    // --- Auswählen (gelb markieren) ---
    buttons.forEach(function(button) {
        button.addEventListener("click", function() {
            if (button.classList.contains("gewaehlt")) {
                // schon gewählt → abwählen
                button.classList.remove("gewaehlt");
            } else {
                const anzahlGewaehlt = document.querySelectorAll(".antwort-option.gewaehlt").length;
                if (anzahlGewaehlt < maxAuswahl) {
                    button.classList.add("gewaehlt");
                }
            }
        });
    });

    // --- Bestätigen (prüfen, färben, speichern) ---
    bestaetigenBtn.addEventListener("click", function() {
        const gewaehlte = document.querySelectorAll(".antwort-option.gewaehlt");
                // Wie viele müssen es sein?
        const anzahlNoetig = (typ === "mc_2aus5") ? 2 : 1;

        if (gewaehlte.length !== anzahlNoetig) {
            fehlermeldung.textContent = (anzahlNoetig === 2)
                ? "Bitte wähle genau zwei Antworten aus."
                : "Bitte wähle eine Antwort aus.";
            fehlermeldung.style.display = "block";
            return;
        }
        fehlermeldung.style.display = "none";
        if (gewaehlte.length === 0) return;   // nichts gewählt → nichts tun

        // Lösung(en) einlesen
        let loesung = aufgabeDiv.dataset.loesung;
        let loesungsListe;
        if (typ === "mc_2aus5") {
            loesungsListe = JSON.parse(loesung);   // ["...", "..."]
        } else {
            loesungsListe = [loesung];             // einzelner Wert → Liste mit 1
        }

        // gewählte Werte einsammeln
        const gewaehlteWerte = Array.from(gewaehlte).map(b => b.dataset.wert);

        // richtig? → gewählte Menge muss EXAKT der Lösungsmenge entsprechen
        const richtig =
            gewaehlteWerte.length === loesungsListe.length &&
            gewaehlteWerte.every(w => loesungsListe.includes(w));

        // Einfärben: richtige immer grün, falsch gewählte rot
        buttons.forEach(function(button) {
            const wert = button.dataset.wert;
            const warGewaehlt = button.classList.contains("gewaehlt");
            button.classList.remove("gewaehlt");

            if (loesungsListe.includes(wert)) {
                button.classList.add("richtig");
            } else if (warGewaehlt) {
                button.classList.add("falsch");
            }
            button.disabled = true;
        });

        bestaetigenBtn.style.display = "none";
        weiterBtn.style.display = "inline-block";

        // speichern
        fetch("/antwort-speichern", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ aufgabe_id: aufgabeId, war_richtig: richtig })
        });
    });
}