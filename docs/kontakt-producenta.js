(() => {
  const panel = document.getElementById("manufacturer-contact");
  if (!panel) return;

  const form = panel.querySelector("form");
  const status = panel.querySelector('[role="status"]');
  const audio = panel.querySelector(".manufacturer-contact-audio");
  const greeting = new Audio("jarek-strejczek-powitanie.mp3");
  greeting.preload = "none";

  const greetingDayKey = "italpolglass-greeting-day";
  const today = () => new Date().toDateString();
  let playedDay = "";

  function playedToday() {
    try {
      return playedDay === today() || localStorage.getItem(greetingDayKey) === today();
    } catch {
      return playedDay === today();
    }
  }

  function stopGreeting() {
    greeting.pause();
    greeting.currentTime = 0;
  }

  function updateAudioButton() {
    audio.hidden = greeting.paused && playedToday();
    audio.textContent = greeting.paused ? "Odsłuchaj powitanie" : "Zatrzymaj powitanie";
  }

  greeting.addEventListener("playing", () => {
    if (playedToday()) {
      // The sound may have started in a different tab while this one was loading.
      if (playedDay !== today()) stopGreeting();
      return;
    }
    playedDay = today();
    try {
      localStorage.setItem(greetingDayKey, playedDay);
    } catch {
      // Keep the limit for this page when browser storage is unavailable.
    }
    updateAudioButton();
  });
  greeting.addEventListener("pause", updateAudioButton);
  greeting.addEventListener("ended", updateAudioButton);
  window.addEventListener("storage", (event) => {
    if (event.key === greetingDayKey) updateAudioButton();
  });

  async function playGreeting(userRequested) {
    if (playedToday()) {
      updateAudioButton();
      return;
    }
    try {
      await greeting.play();
    } catch (error) {
      if (userRequested && error.name !== "AbortError") {
        status.textContent = "Nie udało się odtworzyć powitania.";
      }
    }
  }

  audio.addEventListener("click", () => {
    if (greeting.paused) {
      playGreeting(true);
    } else {
      stopGreeting();
    }
  });

  window.setTimeout(() => {
    panel.hidden = false;
    updateAudioButton();
    playGreeting(false);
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
