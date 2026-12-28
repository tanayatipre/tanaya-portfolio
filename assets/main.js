document.documentElement.classList.add('js');
const today = new Date();
for (const node of document.querySelectorAll('[data-end=""]')) {
  const [year, month] = node.dataset.start.split('-').map(Number);
  const months = (today.getFullYear()-year)*12 + today.getMonth() + 2 - month;
  node.textContent = [[Math.floor(months/12),'yr'], [months%12,'mo']]
    .filter(([count]) => count).map(([n, unit]) => n+' '+unit+(n>1?'s':'')).join(' ');
}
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

const motion = matchMedia('(prefers-reduced-motion: reduce)');
const typed = document.getElementById('typed');
if (typed && !motion.matches) {
  const title = typed.textContent;
  let count = 0;
  function type() {
    count = motion.matches ? title.length : count + 1;
    typed.textContent = title.slice(0, count);
    typed.classList.toggle('active', count < title.length);
    if (count < title.length) setTimeout(type, 80);
  }
  type();
}

const gallery = document.getElementById('gallery');
if (gallery) {
  const viewer = document.getElementById('viewer');
  let start, origin, dragged = false;
  gallery.addEventListener('pointerdown', event => {
    dragged = false;
    if (event.pointerType !== 'mouse' || event.button !== 0) return;
    start = event.clientX;
    origin = gallery.scrollLeft;
  });
  gallery.addEventListener('dragstart', event => event.preventDefault());
  gallery.addEventListener('pointermove', event => {
    if (start == null || !event.buttons) return;
    if (Math.abs(start-event.clientX) > 5) {
      dragged = true;
      gallery.setPointerCapture(event.pointerId);
      gallery.classList.add('dragging');
    }
    if (dragged) gallery.scrollLeft = origin + start - event.clientX;
  });
  function release() {
    start = null;
    gallery.classList.remove('dragging');
  }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  gallery.addEventListener('keydown', event => {
    dragged = false;
    if (!['ArrowLeft','ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    const step = event.key === 'ArrowLeft' ? -1 : 1;
    const links = [...gallery.querySelectorAll('a')];
    if (links.includes(event.target)) links[links.indexOf(event.target)+step]?.focus();
    else gallery.scrollBy({left:step*(gallery.children[1].offsetLeft-gallery.children[0].offsetLeft), behavior:motion.matches?'instant':'smooth'});
  });
  gallery.addEventListener('click', event => {
    if (dragged) { event.preventDefault(); return; }
    const link = event.target.closest('.preview');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || !viewer.showModal) return;
    event.preventDefault();
    viewer.querySelector('img').src = link.href;
    viewer.querySelector('p').textContent = link.querySelector('h3').textContent;
    viewer.showModal();
  });
  viewer.querySelector('button').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', event => {
    if (event.target === viewer) viewer.close();
  });
}
