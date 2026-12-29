// Mobile menu.
(() => {
  const b = document.querySelector('.menu');
  const nav = document.getElementById('nav');
  if (!b || !nav) return;
  b.addEventListener('click', () => { const open = nav.classList.toggle('open'); b.setAttribute('aria-expanded', String(open)); });
})();
