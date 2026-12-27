const b = document.getElementById('theme');
const root = document.documentElement;
const dark = () => root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
const label = () => b.setAttribute("aria-label", dark() ? "Switch to light mode" : "Switch to dark mode");
b.style.visibility = "";
label();
b.addEventListener('click', () => {
  root.dataset.theme = dark() ? 'light' : 'dark';
  try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
  label();
});
