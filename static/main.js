const locale = document.documentElement.lang === "fa" ? "fa-IR" : "en-US";
document.getElementById("year").textContent = new Date()
  .getFullYear()
  .toLocaleString(locale, { useGrouping: false });

const burger = document.querySelector(".burger");
const menu = document.getElementById("menu");

function setMenu(open) {
  menu.classList.toggle("open", open);
  burger.setAttribute("aria-expanded", open);
}

burger.addEventListener("click", () =>
  setMenu(!menu.classList.contains("open"))
);
menu.addEventListener("click", (e) => {
  if (e.target.closest("a")) setMenu(false);
});
