(() => {
 const body = document.body, toggle = document.getElementById("themeToggle");
 const saved = localStorage.getItem("ara7-theme");
 if (saved === "light") body.classList.add("light");
 toggle?.addEventListener("click", () => {
   body.classList.toggle("light");
   localStorage.setItem("ara7-theme", body.classList.contains("light") ? "light" : "dark");
 });
 let zoom = 100;
 document.getElementById("fontUp")?.addEventListener("click", () => { zoom = Math.min(125, zoom + 5); document.documentElement.style.fontSize = zoom + "%"; });
 document.getElementById("fontDown")?.addEventListener("click", () => { zoom = Math.max(85, zoom - 5); document.documentElement.style.fontSize = zoom + "%"; });
})();
