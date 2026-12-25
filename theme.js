// Inlined in the head to apply the saved palette before the first paint.
(() => {
  const key = 'tanaya-portfolio-theme';
  const system = matchMedia('(prefers-color-scheme: dark)');
  const offline = location.protocol === 'file:';
  let choice = offline ? new URLSearchParams(location.search).get('theme') : null;
  try {
    choice ||= localStorage.getItem(key);
  } catch {
    // The toggle still works when the browser blocks local storage.
  }

  function render() {
    const dark = choice ? choice === 'dark' : system.matches;
    const theme = dark ? 'dark' : 'light';
    document.documentElement.dataset.theme = theme;
    const button = document.getElementById('theme');
    if (!button) return;
    button.setAttribute('aria-pressed', String(dark));
    button.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
    // Browsers may isolate storage between individual files during offline review.
    if (offline && choice) {
      for (const link of document.querySelectorAll('a[href*=".html"]')) {
        const target = new URL(link.href);
        if (target.protocol !== 'file:') continue;
        target.searchParams.set('theme', theme);
        link.href = target.href;
      }
    }
  }

  render();
  system.addEventListener('change', render);
  document.addEventListener('DOMContentLoaded', () => {
    render();
    document.getElementById('theme').addEventListener('click', () => {
      choice = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      try {
        localStorage.setItem(key, choice);
      } catch {
        // Keep the in-memory preference for this visit.
      }
      if (offline && location.search) {
        const current = new URL(location.href);
        current.searchParams.set('theme', choice);
        try { history.replaceState(null, '', current); } catch { /* Local file restrictions. */ }
      }
      render();
    });
  });
})();
