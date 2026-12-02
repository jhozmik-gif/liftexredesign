const menu = document.querySelector('.menu');
const navigation = document.querySelector('#navigace');
function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  navigation.classList.toggle('open', open);
}
menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') === 'false'));
document.querySelector('.header').addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    menu.focus();
  }
});

const hero = document.querySelector('.hero');
const header = document.querySelector('.header');
const motionOff = matchMedia('(prefers-reduced-motion: reduce)');
let updatePending = false;
function updateScroll() {
  header.classList.toggle('scrolled', scrollY > 8);
  if (hero && !motionOff.matches && scrollY <= hero.offsetHeight) {
    hero.style.setProperty('--parallax', Math.min(20, scrollY * .035) + 'px');
  }
  updatePending = false;
}
addEventListener('scroll', () => {
  if (!updatePending) {
    updatePending = true;
    requestAnimationFrame(updateScroll);
  }
}, { passive: true });
updateScroll();

const slider = document.querySelector('#height');
if (slider) {
  const arms = [...document.querySelectorAll('#arms line')];
  const deck = document.querySelector('#deck rect');
  const pivot = document.querySelector('#pivot');
  function moveLift() {
    const value = Number(slider.value);
    const y = 206 - 163 * value / 100;
    const rise = 252 - (y + 22);
    const halfSpan = Math.sqrt(290 ** 2 - rise ** 2) / 2;
    deck.setAttribute('y', y);
    pivot.setAttribute('cx', 270);
    pivot.setAttribute('cy', (y + 22 + 252) / 2);
    for (const [i, arm] of arms.entries()) {
      const offset = i === 0 ? halfSpan : -halfSpan;
      arm.setAttribute('x1', 270 - offset);
      arm.setAttribute('x2', 270 + offset);
      arm.setAttribute('y2', y + 22);
    }
    slider.setAttribute('aria-valuetext', value + ' % rozsahu modelu');
  }
  slider.addEventListener('input', moveLift);
  moveLift();
  const partInfo = {
    deck: 'Stůl nese přepravovaný materiál a mění výšku spolu s rameny.',
    arms: 'Křížená ramena se otáčejí kolem středového čepu a vedou stůl při zdvihu.',
    base: 'Základna podpírá nůžkový mechanismus.',
  };
  const points = document.querySelectorAll('[data-part]');
  for (const point of points) {
    point.addEventListener('click', () => {
      for (const button of points) {
        const selected = button === point;
        button.setAttribute('aria-pressed', String(selected));
        document.getElementById(button.dataset.part).classList.toggle('part-selected', selected);
      }
      document.querySelector('#part-info').textContent = partInfo[point.dataset.part];
    });
  }
}

const filters = document.querySelectorAll('[data-filter]');
const categories = document.querySelectorAll('[data-category]');
for (const filter of filters) {
  filter.addEventListener('click', () => {
    const category = filter.dataset.filter;
    for (const button of filters) button.setAttribute('aria-pressed', String(button === filter));
    let visible = 0;
    for (const item of categories) {
      item.hidden = category !== 'all' && item.dataset.category !== category;
      if (!item.hidden) visible++;
    }
    document.querySelector('#filter-status').textContent = 'Počet zobrazených galerií: ' + visible;
  });
}

const photos = document.querySelectorAll('[data-enlarge]');
if (photos.length) {
  const dialog = document.createElement('dialog');
  dialog.setAttribute('aria-label', 'Zvětšený ilustrační snímek');
  const close = document.createElement('button');
  close.className = 'button dark-outline';
  close.type = 'button';
  close.textContent = 'Zavřít snímek';
  close.addEventListener('click', () => dialog.close());
  const image = new Image();
  dialog.append(close, image);
  document.body.append(dialog);
  for (const photo of photos) {
    photo.addEventListener('click', () => {
      const thumbnail = photo.querySelector('img');
      image.src = thumbnail.currentSrc || thumbnail.src;
      image.alt = thumbnail.alt;
      dialog.showModal();
    });
  }
}

const form = document.querySelector('#inquiry');
if (form) {
  const formFields = [...form.querySelectorAll('input,select,textarea')];
  const product = document.querySelector('#typ');
  const selectedProduct = new URLSearchParams(location.search).get('produkt');
  if ([...product.options].some(option => option.value === selectedProduct)) product.value = selectedProduct;

  const attachment = document.querySelector('#attachment');
  const attachmentStatus = document.querySelector('#attachment-state');
  const result = document.querySelector('#result');
  function setAttachment(active) {
    attachment.setAttribute('aria-pressed', String(active));
    attachment.textContent = active ? 'Odebrat ukázkovou přílohu' : 'Přidat ukázkovou přílohu';
    attachmentStatus.textContent = active ? 'Přidán ukázkový soubor vykres.pdf.' : 'Výběr souboru je simulovaný.';
  }
  attachment.addEventListener('click', () => setAttachment(attachment.getAttribute('aria-pressed') === 'false'));

  function checkField(field) {
    const value = field.value.trim();
    let message = '';
    if (field.hasAttribute('data-required') && !value) message = 'Vyplňte toto pole.';
    else if (field.validity.typeMismatch) message = 'Zadejte e-mail ve správném formátu.';
    else if (!field.validity.valid) message = 'Zadejte kladnou hodnotu v celých číslech.';
    field.toggleAttribute('data-error', Boolean(message));
    field.setAttribute('aria-invalid', String(Boolean(message)));
    document.getElementById(field.id + '-chyba').textContent = message;
    return !message;
  }
  function checkInquiry() {
    const invalid = formFields.filter(field => !checkField(field));
    if (invalid.length) {
      result.textContent = 'Zkontrolujte zvýrazněná pole.';
      invalid[0].focus();
      return;
    }
    form.reset();
    setAttachment(false);
    result.textContent = 'Kontrola proběhla úspěšně. Zkušební údaje byly vymazány a nic se neodeslalo.';
    result.focus();
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    checkInquiry();
  });
  document.querySelector('#check-inquiry').addEventListener('click', checkInquiry);
  for (const field of formFields) {
    if (field.hasAttribute('data-required')) field.setAttribute('aria-required', 'true');
    field.addEventListener('input', () => {
      if (field.hasAttribute('data-error')) checkField(field);
      if (result.textContent) result.textContent = '';
    });
  }
  form.hidden = false;
}

if ('IntersectionObserver' in window && !motionOff.matches) {
  const reveals = new IntersectionObserver((entries, observer) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('revealed');
      observer.unobserve(entry.target);
    }
  }, { threshold: .12 });
  for (const element of document.querySelectorAll('[data-reveal]')) {
    if (element.getBoundingClientRect().top < innerHeight) continue;
    element.classList.add('reveal-ready');
    reveals.observe(element);
  }
}
