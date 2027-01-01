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

  const submitButton = form.querySelector('button[type="submit"]');
  const endpoint = "https://sklep.makrybo.pl/italpol-contact/index.php";
  let sending = false;

  form.addEventListener("input", () => {
    if (!sending) status.textContent = "";
  });
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (sending) return;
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
    if (!form.reportValidity()) return;

    sending = true;
    submitButton.disabled = true;
    submitButton.textContent = "Wysyłanie…";
    status.textContent = "Przesyłanie zgłoszenia…";
    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "text/plain;charset=UTF-8" },
        credentials: "omit",
        signal: controller.signal,
        body: JSON.stringify({ manufacturer: form.dataset.manufacturer, phone, email }),
      });
      const result = await response.json();
      if (!response.ok || result.ok !== true) {
        status.textContent = typeof result.message === "string" && result.message
          ? result.message : "Nie udało się wysłać zgłoszenia. Spróbuj ponownie.";
        return;
      }
      form.reset();
      status.textContent = "Dziękuję za kontakt. Zgłoszenie zostało przyjęte do wysłania.";
    } catch {
      status.textContent = "Nie udało się potwierdzić wysyłki. Przed ponowną próbą odczekaj chwilę.";
    } finally {
      window.clearTimeout(timeout);
      sending = false;
      submitButton.disabled = false;
      submitButton.textContent = "Wyślij";
    }
  });
})();
