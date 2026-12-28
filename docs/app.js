const menuButton = document.querySelector('#toggle');
menuButton.onclick = () => {
  const open = document.querySelector('nav').classList.toggle('open');
  menuButton.setAttribute('aria-expanded', open);
};
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
    menuButton.click();
    menuButton.focus();
  }
});
const slides = [...document.querySelectorAll('.slide')];
let index = 0;
document.querySelectorAll('.controls button').forEach((button, direction) => {
  button.onclick = () => {
    slides[index].hidden = true;
    index = (index + (direction ? 1 : -1) + slides.length) % slides.length;
    const slide = slides[index];
    slide.hidden = false;
    document.querySelector('progress').value = index + 1;
    document.querySelector('.controls b').textContent = '0' + (index + 1);
    const target = document.querySelector('.controls a');
    target.href = slide.dataset.url;
    target.textContent = slide.alt + ' →';
  };
});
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
