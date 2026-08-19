const zahlDiv = document.querySelector("#zahl");

if (zahlDiv) {
    const eingabe = document.querySelector("#zahl-eingabe");
    const aufgabeId = zahlDiv.dataset.aufgabeId;
    const loesung = zahlDiv.dataset.loesung;
    const bestaetigenBtn = document.querySelector("#bestaetigen");
    const weiterBtn = document.querySelector("#weiter");
    const fehlermeldung = document.querySelector("#fehlermeldung");

    // Normalisieren: Komma→Punkt, Leerzeichen weg, für fairen Vergleich
    function normalisiere(wert) {
        return wert.trim().replace(",", ".");
    }

    bestaetigenBtn.addEventListener("click", function() {
        const eingegeben = eingabe.value;

        // leer?
        if (eingegeben.trim() === "") {
            fehlermeldung.textContent = "Bitte gib ein Ergebnis ein.";
            fehlermeldung.style.display = "block";
            return;
        }
        fehlermeldung.style.display = "none";

        // Vergleich nach Normalisierung (numerisch → tolerant)
        const richtig = parseFloat(normalisiere(eingegeben)) === parseFloat(normalisiere(loesung));

        // Feedback
        eingabe.disabled = true;
        eingabe.classList.add(richtig ? "richtig" : "falsch");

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