document.documentElement.classList.add('js');
document.querySelector('#year').textContent = new Date().getFullYear();
const menu = document.querySelector('button[aria-controls="nav"]');
const nav = document.getElementById('nav');
const narrow = matchMedia('(max-width:800px)');

function toggleMenu(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  if (open) nav.querySelector('a').focus();
}

menu.addEventListener('click', () => toggleMenu(!nav.classList.contains('open')));
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) toggleMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    toggleMenu(false);
    menu.focus();
  }
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('header')) toggleMenu(false);
});
narrow.addEventListener('change', () => toggleMenu(false));

if ('IntersectionObserver' in window && matchMedia('(prefers-reduced-motion:no-preference)').matches) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        entry.target.classList.add('enter');
        observer.unobserve(entry.target);
      }
    }
  });
  document.querySelectorAll('.section h2, .project, .job, .grid, .degree').forEach(node => observer.observe(node));
}
