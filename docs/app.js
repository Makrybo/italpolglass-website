const menuButton = document.querySelector('#toggle');
const menu = document.querySelector('#menu');
const navGroups = [...menu.querySelectorAll('details')];

menuButton.onclick = () => {
  const open = menu.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', open);
  if (!open) navGroups.forEach(group => group.open = false);
};
for (const group of navGroups) {
  group.addEventListener('toggle', () => {
    if (group.open) navGroups.filter(other => other !== group).forEach(other => other.open = false);
  });
}
document.addEventListener('click', event => {
  for (const group of navGroups) if (!group.contains(event.target)) group.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const openGroup = navGroups.find(group => group.open);
  if (openGroup) {
    openGroup.open = false;
    openGroup.querySelector('summary').focus();
  } else if (menuButton.getAttribute('aria-expanded') === 'true') {
    menuButton.click();
    menuButton.focus();
  }
});
const hero = document.querySelector('.hero');
if (hero) {
  const slides = [...hero.querySelectorAll('.slide')];
  const primary = hero.querySelector('.btn');
  const heading = hero.querySelector('h1');
  const originalHeading = heading.innerHTML;
  const background = hero.querySelector('.hero-link');
  const caption = hero.querySelector('.controls a');
  const pause = hero.querySelector('.pause');
  let paused = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let index = 0;
  let timer;

  function schedule() {
    clearTimeout(timer);
    pause.classList.toggle('paused', paused);
    pause.setAttribute('aria-label', paused ? 'Wznów pokaz' : 'Wstrzymaj pokaz');
    if (!paused && !document.hidden && !hero.querySelector('a:focus-visible')) {
      timer = setTimeout(() => changeSlide(1), 5000);
    }
  }

  function changeSlide(step) {
    slides[index].hidden = true;
    index = (index + step + slides.length) % slides.length;
    const slide = slides[index];
    slide.hidden = false;
    hero.querySelector('small span').textContent = slide.dataset.brand;
    hero.querySelector('p').textContent = slide.dataset.description;
    if (slide.dataset.title) {
      heading.textContent = slide.dataset.title;
    } else {
      heading.innerHTML = originalHeading;
    }
    primary.textContent = (slide.dataset.cta || 'Poznaj ' + slide.dataset.brand) + '  →';
    primary.href = background.href = caption.href = slide.dataset.url;
    caption.textContent = (slide.dataset.title || slide.alt) + ' →';
    hero.querySelector('progress').value = index + 1;
    hero.querySelector('.controls b').textContent = String(index + 1).padStart(2, '0');
    schedule();
  }

  hero.querySelector('.previous').onclick = () => changeSlide(-1);
  hero.querySelector('.next').onclick = () => changeSlide(1);
  pause.onclick = () => {
    paused = !paused;
    schedule();
  };
  hero.addEventListener('focusin', schedule);
  hero.addEventListener('focusout', schedule);
  document.addEventListener('visibilitychange', schedule);
  schedule();
}

document.querySelectorAll('img').forEach(img => {
  img.onerror = () => img.style.opacity = '0';
  if (img.complete && !img.naturalWidth) img.onerror();
});
const filters = document.querySelector('.filters');
if (filters) {
  const normalize = s => s.toLowerCase().replaceAll('ł','l').normalize('NFD').replace(/[^a-z0-9]/g,'');
  const input = filters.querySelector('input');
  const update = () => {
    let count = 0;
    const brand = filters.querySelector('#brand')?.value;
    const tech = filters.querySelector('#tech').value;
    document.querySelectorAll('.card').forEach(card => {
      const match = input.value.trim().split(/\s+/).every(word =>
        normalize(card.textContent + card.dataset.tech).includes(normalize(word)));
      card.hidden = !match || (brand && card.dataset.brand !== brand) ||
        (tech && !card.dataset.tech.split(',').includes(tech));
      if (!card.hidden) count++;
    });
    document.querySelector('[role=status]').textContent = count ? 'Liczba wyników: ' + count : 'Brak wyników. Zmień kryteria wyszukiwania.';
  };
  filters.oninput = update;
  filters.querySelector('button').onclick = () => {
    filters.querySelectorAll('input,select').forEach(field => field.value = '');
    update();
    input.focus();
  };
  window.addEventListener('pageshow',update);
}
