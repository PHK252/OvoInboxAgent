document.addEventListener("DOMContentLoaded", () => {
  const button = document.getElementById("analyzeButton");

  button.addEventListener("click", () => {
    button.textContent = "Coming soon...";
    button.disabled = true;
  });
});