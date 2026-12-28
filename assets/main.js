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

const motion = matchMedia('(prefers-reduced-motion: reduce)');
const typed = document.getElementById('typed');
if (typed) {
  const title = typed.textContent;
  const pause = document.createElement('button');
  pause.type = 'button';
  pause.className = 'pause';
  typed.after(pause);
  let timer;
  let paused = false;

  function type(index, direction) {
    typed.textContent = title.slice(0, index);
    const complete = index === title.length;
    const step = complete ? -1 : index === 0 ? 1 : direction;
    const delay = complete ? 1100 : step === 1 ? 80 : 30;
    timer = setTimeout(() => type(index + step, step), delay);
  }

  function updateTyping() {
    clearTimeout(timer);
    pause.hidden = motion.matches;
    const label = paused ? 'Resume typing animation' : 'Pause typing animation';
    pause.setAttribute('aria-label', label);
    pause.title = label;
    pause.classList.toggle('stopped', paused);
    typed.classList.toggle('active', !paused && !motion.matches);
    if (paused || motion.matches || document.hidden) typed.textContent = title;
    else type(1, 1);
  }
  pause.addEventListener('click', () => { paused = !paused; updateTyping(); });
  motion.addEventListener('change', updateTyping);
  document.addEventListener('visibilitychange', updateTyping);
  updateTyping();
}

const gallery = document.getElementById('gallery');
if (gallery) {
  const [previous, next] = document.querySelectorAll('.gallery-controls button');
  const viewer = document.getElementById('viewer');
  function updateControls() {
    previous.disabled = gallery.scrollLeft <= 2;
    next.disabled = gallery.scrollLeft + gallery.clientWidth >= gallery.scrollWidth - 2;
  }
  function move(direction) {
    const step = gallery.children[1].offsetLeft - gallery.children[0].offsetLeft;
    gallery.scrollBy({left:step * direction, behavior:motion.matches ? 'instant' : 'smooth'});
  }
  previous.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  gallery.addEventListener('scroll', updateControls, {passive:true});
  if ('ResizeObserver' in window) {
    new ResizeObserver(updateControls).observe(gallery);
  } else {
    window.addEventListener('resize', updateControls);
    window.addEventListener('load', updateControls);
  }
  gallery.addEventListener('keydown', event => {
    if (event.target !== gallery) return;
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      move(event.key === 'ArrowLeft' ? -1 : 1);
    }
  });
  gallery.addEventListener('click', event => {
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
