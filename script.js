const now = new Date();

const yearNode = document.getElementById("year");
if (yearNode) {
  yearNode.textContent = now.getFullYear();
}

const deployStamp = document.getElementById("deploy-stamp");
if (deployStamp) {
  deployStamp.textContent = now.toLocaleString();
}

const demoButtons = document.querySelectorAll("[data-demo-button]");
demoButtons.forEach((demoButton) => {
  demoButton.addEventListener("click", () => {
    const original = demoButton.textContent;
    demoButton.textContent = "Request received";
    demoButton.disabled = true;
    setTimeout(() => {
      demoButton.textContent = original;
      demoButton.disabled = false;
    }, 1800);
  });
});
