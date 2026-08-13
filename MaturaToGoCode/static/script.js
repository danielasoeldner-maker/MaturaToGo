const buttons = document.querySelectorAll(".antwort-option");
const aufgabeDiv = document.querySelector("#aufgabe");
const loesung = aufgabeDiv.dataset.loesung;
const aufgabeId = aufgabeDiv.dataset.aufgabeId;

buttons.forEach(function(button) {
    button.addEventListener("click", function() {
        const gewaehlt = button.textContent.trim();

        // Einfärben (wie bisher)
        if (gewaehlt === loesung) {
            button.classList.add("richtig");
        } else {
            button.classList.add("falsch");
        }

        // NEU: ans Backend schicken
        fetch("/antwort-speichern", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                aufgabe_id: aufgabeId,
                antwort: gewaehlt
            })
        });
    });
});