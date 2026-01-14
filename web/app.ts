const output = document.getElementById("output") as HTMLParagraphElement;
const generateButton = document.getElementById("generateButton") as HTMLButtonElement;
const seedButton = document.getElementById("seedButton") as HTMLButtonElement;

function updateOutput(text: string): void {
  output.textContent = text || "No output yet.";
}

generateButton.addEventListener("click", () => {
  const seed = (document.getElementById("seedInput") as HTMLInputElement).value;
  const length = parseInt((document.getElementById("lengthInput") as HTMLInputElement).value, 10);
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
