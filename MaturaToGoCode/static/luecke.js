const lueckeDiv = document.querySelector("#luecke");

if (lueckeDiv) {
    const aufgabeId = lueckeDiv.dataset.aufgabeId;
    const loesung = JSON.parse(lueckeDiv.dataset.loesung);
    const bestaetigenBtn = document.querySelector("#bestaetigen");
    const weiterBtn = document.querySelector("#weiter");
    const fehlermeldung = document.querySelector("#fehlermeldung");
    const bloecke = document.querySelectorAll(".luecke-block");

    // Auswählen: pro Block eine Option, nochmal klicken = abwählen
    document.querySelectorAll(".luecke-option").forEach(function(button) {
        button.addEventListener("click", function() {
            const block = button.dataset.block;

            if (button.classList.contains("gewaehlt")) {
                button.classList.remove("gewaehlt");
            } else {
                document.querySelectorAll('.luecke-option[data-block="' + block + '"]')
                    .forEach(b => b.classList.remove("gewaehlt"));
                button.classList.add("gewaehlt");
            }
        });
    });

    bestaetigenBtn.addEventListener("click", function() {
        const gewaehlt = [];
        bloecke.forEach(function(block, i) {
            const aktiv = block.querySelector(".luecke-option.gewaehlt");
            gewaehlt[i] = aktiv ? aktiv.dataset.wert : "";
        });

        if (gewaehlt.includes("")) {
            fehlermeldung.textContent = "Bitte wähle in jeder Lücke eine Option.";
            fehlermeldung.style.display = "block";
            return;
        }
        fehlermeldung.style.display = "none";

        const richtig = gewaehlt.every((wert, i) => wert === loesung[i]);

        bloecke.forEach(function(block, i) {
            block.querySelectorAll(".luecke-option").forEach(function(button) {
                const warGewaehlt = button.classList.contains("gewaehlt");
                button.classList.remove("gewaehlt");
                button.disabled = true;
                if (button.dataset.wert === loesung[i]) {
                    button.classList.add("richtig");
                } else if (warGewaehlt) {
                    button.classList.add("falsch");
                }
            });
        });

        bestaetigenBtn.style.display = "none";
        weiterBtn.style.display = "inline-block";

        fetch("/antwort-speichern", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ aufgabe_id: aufgabeId, war_richtig: richtig })
        });
    });
}