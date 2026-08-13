
const buttons = document.querySelectorAll(".antwort-option");
const aufgabeDiv = document.querySelector("#aufgabe");
const loesung = aufgabeDiv.dataset.loesung;

buttons.forEach(function(button) {
    button.addEventListener("click", function() {
        if (button.textContent.trim() === loesung) {
            button.classList.add("richtig");
        } else {
            button.classList.add("falsch");
        }
    });
});