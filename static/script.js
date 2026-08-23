const password = document.getElementById("password");
const score = document.getElementById("score");
const strength = document.getElementById("strength");
const progressBar = document.getElementById("progressBar");
const length = document.getElementById("length");
const entropy = document.getElementById("entropy");
const suggestionList = document.getElementById("suggestionList");

let timer;
async function checkPassword() {
  const value = password.value;
  length.textContent = value.length;
  if (!value) {
    score.textContent = "0/100";
    strength.textContent = "Waiting";
    strength.className = "badge neutral";
    progressBar.style.width = "0%";
    entropy.textContent = "0 bits";
    suggestionList.innerHTML = "<li>Enter a password to begin.</li>";
    return;
  }
  const response = await fetch("/api/check", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({password:value})
  });
  const data = await response.json();
  score.textContent = `${data.score}/100`;
  strength.textContent = data.strength;
  strength.className = "badge " + data.strength.toLowerCase().replace(" ","-");
  progressBar.style.width = data.score + "%";
  entropy.textContent = data.entropy + " bits";
  suggestionList.innerHTML = data.suggestions.length
    ? data.suggestions.map(x => `<li>${x}</li>`).join("")
    : "<li>Excellent! No major weaknesses detected.</li>";
}

password.addEventListener("input", () => {
  clearTimeout(timer);
  timer = setTimeout(checkPassword, 120);
});

document.getElementById("togglePassword").addEventListener("click", (e) => {
  const show = password.type === "password";
  password.type = show ? "text" : "password";
  e.currentTarget.textContent = show ? "🙈" : "👁";
});

const genLength = document.getElementById("genLength");
const genLengthValue = document.getElementById("genLengthValue");
const generated = document.getElementById("generated");

async function generate() {
  const response = await fetch(`/api/generate?length=${genLength.value}`);
  const data = await response.json();
  generated.value = data.password;
}

genLength.addEventListener("input", () => {
  genLengthValue.textContent = genLength.value;
});
document.getElementById("generateBtn").addEventListener("click", generate);

document.getElementById("copyBtn").addEventListener("click", async () => {
  if (!generated.value) await generate();
  await navigator.clipboard.writeText(generated.value);
  const btn = document.getElementById("copyBtn");
  btn.textContent = "Copied!";
  setTimeout(() => btn.textContent = "Copy", 1200);
});

generate();
