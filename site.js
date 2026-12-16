const menuToggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');

if (menuToggle && nav) {
  const setMenuState = (open) => {
    nav.classList.toggle('open', open);
    menuToggle.setAttribute('aria-expanded', String(open));
  };

  menuToggle.addEventListener('click', () => {
    setMenuState(!nav.classList.contains('open'));
  });

  nav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => setMenuState(false));
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') setMenuState(false);
  });
}

document.querySelectorAll('[data-year]').forEach((el) => {
  el.textContent = new Date().getFullYear();
});

const diagnostic = document.querySelector('[data-diagnostic]');
if (diagnostic) {
  const steps = [...diagnostic.querySelectorAll('[data-step]')];
  let current = 0;
  const progress = diagnostic.querySelector('[data-progress]');
  const next = diagnostic.querySelector('[data-next]');
  const result = diagnostic.querySelector('[data-result]');
  const render = () => {
    steps.forEach((step, index) => { step.hidden = index !== current; });
    if (progress) progress.style.width = `${((current + 1) / steps.length) * 100}%`;
    if (next) next.textContent = current === steps.length - 1 ? 'Ver meu diagnóstico →' : 'Próxima →';
  };
  next?.addEventListener('click', () => {
    const active = steps[current];
    const required = [...active.querySelectorAll('[required]')];
    if (required.some((field) => !field.checkValidity())) {
      active.querySelector(':invalid')?.focus();
      return;
    }
    if (current < steps.length - 1) {
      current += 1;
      render();
    } else {
      result.hidden = false;
      steps.forEach((step) => { step.hidden = true; });
      next.hidden = true;
      const name = diagnostic.querySelector('[name=name]')?.value || 'sua empresa';
      result.querySelector('[data-lead]').textContent = name;
    }
  });
  render();
}
