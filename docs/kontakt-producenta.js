(() => {
  const panel = document.getElementById("manufacturer-contact");
  if (!panel) return;

  const form = panel.querySelector("form");
  const status = panel.querySelector('[role="status"]');
  const audio = panel.querySelector(".manufacturer-contact-audio");
  const greeting = new Audio("jarek-strejczek-powitanie.mp3");
  greeting.preload = "none";

  function stopGreeting() {
    greeting.pause();
    greeting.currentTime = 0;
  }

  greeting.addEventListener("play", () => { audio.textContent = "Zatrzymaj powitanie"; });
  greeting.addEventListener("pause", () => { audio.textContent = "Odsłuchaj powitanie"; });
  greeting.addEventListener("ended", () => { audio.textContent = "Odsłuchaj powitanie"; });

  audio.hidden = false;
  audio.addEventListener("click", async () => {
    if (!greeting.paused) {
      stopGreeting();
      return;
    }
    try {
      greeting.currentTime = 0;
      await greeting.play();
    } catch (error) {
      if (error.name !== "AbortError") {
        status.textContent = "Nie udało się odtworzyć powitania.";
      }
    }
  });

  window.setTimeout(() => {
    panel.hidden = false;
    if (navigator.userActivation?.hasBeenActive) {
      greeting.play().catch(() => {
        // A browser can still require a direct click on the playback button.
      });
    }
  }, 5000);

  function closePanel() {
    if (panel.contains(document.activeElement)) {
      panel.previousElementSibling?.querySelector("a")?.focus({ preventScroll: true });
    }
    panel.hidden = true;
    stopGreeting();
  }

  panel.querySelector(".manufacturer-contact-close").addEventListener("click", closePanel);
  panel.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closePanel();
  });

  form.addEventListener("input", () => { status.textContent = ""; });
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const phone = form.elements.phone.value.trim();
    const email = form.elements.email.value.trim();
    if (!phone && !email) {
      status.textContent = "Podaj numer telefonu lub adres e-mail.";
      form.elements.phone.focus();
      return;
    }
    if (phone && (!/^\+?[\d\s().-]+$/.test(phone) || phone.replace(/\D/g, "").length < 7)) {
      status.textContent = "Sprawdź numer telefonu.";
      form.elements.phone.focus();
      return;
    }
    const subject = `Prośba o kontakt – ${form.dataset.manufacturer}`;
    const body = [
      "Dzień dobry, proszę o kontakt w sprawie oferty.",
      `Producent: ${form.dataset.manufacturer}`,
      phone && `Telefon: ${phone}`,
      email && `E-mail: ${email}`,
    ].filter(Boolean).join("\r\n");
    status.textContent = "Aby przekazać dane, wyślij wiadomość w swojej poczcie.";
    window.location.href = `mailto:italpolglass@wp.eu?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
})();
