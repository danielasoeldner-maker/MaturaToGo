const zuordnungDiv = document.querySelector("#zuordnung");

if (zuordnungDiv) {
    const selects = document.querySelectorAll(".zuordnung-select");
    const aufgabeId = zuordnungDiv.dataset.aufgabeId;
    const loesung = JSON.parse(zuordnungDiv.dataset.loesung);   // ["A","B","D","C"]
    const bestaetigenBtn = document.querySelector("#bestaetigen");
    const weiterBtn = document.querySelector("#weiter");
    const fehlermeldung = document.querySelector("#fehlermeldung");

    bestaetigenBtn.addEventListener("click", function() {
        // die gewählten Werte in Reihenfolge einsammeln
        const gewaehlt = Array.from(selects).map(s => s.value);

        // 1. Prüfen: alle ausgefüllt?
        if (gewaehlt.includes("")) {
            zeigeFehler("Bitte ordne jeder Zeile eine Antwort zu.");
            return;
        }

        // 2. Prüfen: keine Antwort doppelt?
        const ohneDoppelte = new Set(gewaehlt);
        if (ohneDoppelte.size !== gewaehlt.length) {
            zeigeFehler("Jede Antwort (A–F) darf nur einmal vergeben werden.");
            return;
        }

        // alles ok → Fehlermeldung ausblenden
        fehlermeldung.style.display = "none";

        // 3. Auswerten: stimmt jede Zuordnung? (Reihenfolge-Vergleich)
        const richtig = gewaehlt.every((wert, i) => wert === loesung[i]);

        // 4. Feedback pro Zeile einfärben
        selects.forEach(function(select, i) {
            select.disabled = true;
            if (select.value === loesung[i]) {
                select.classList.add("richtig");
            } else {
                select.classList.add("falsch");
            }
        });

        bestaetigenBtn.style.display = "none";
        weiterBtn.style.display = "inline-block";

        // 5. speichern
        fetch("/antwort-speichern", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ aufgabe_id: aufgabeId, war_richtig: richtig })
        });
    });

    function zeigeFehler(text) {
        fehlermeldung.textContent = text;
        fehlermeldung.style.display = "block";
    }
}