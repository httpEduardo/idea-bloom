"use strict";
const output = document.getElementById("output");
const generateButton = document.getElementById("generateButton");
const seedButton = document.getElementById("seedButton");
function updateOutput(text) {
    output.textContent = text || "No output yet.";
}
generateButton.addEventListener("click", () => {
    const seed = document.getElementById("seedInput").value;
    const length = parseInt(document.getElementById("lengthInput").value, 10);
    fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ seed, length }),
    })
        .then((res) => res.json())
        .then((data) => updateOutput(data.text || ""));
});
seedButton.addEventListener("click", () => {
    fetch("/api/seed", { method: "POST" })
        .then((res) => res.json())
        .then(() => updateOutput("Sample corpus loaded. Generate to see ideas."));
});
