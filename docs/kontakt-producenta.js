(() => {
  const panel = document.getElementById("manufacturer-contact");
  if (!panel) return;

  const form = panel.querySelector("form");
  const status = panel.querySelector('[role="status"]');
  const audio = panel.querySelector(".manufacturer-contact-audio");
  const canSpeak = "speechSynthesis" in window && "SpeechSynthesisUtterance" in window;

  function speak() {
    const greeting = new SpeechSynthesisUtterance("Zapraszam do kontaktu.");
    greeting.lang = "pl-PL";
    const voice = speechSynthesis.getVoices().find((item) => item.lang.toLowerCase().startsWith("pl"));
    if (voice) greeting.voice = voice;
    speechSynthesis.cancel();
    speechSynthesis.speak(greeting);
  }

  if (canSpeak) {
    audio.hidden = false;
    audio.addEventListener("click", speak);
  }

  window.setTimeout(() => {
    panel.hidden = false;
    if (canSpeak && navigator.userActivation?.hasBeenActive) speak();
  }, 5000);

  function closePanel() {
    if (panel.contains(document.activeElement)) {
      panel.previousElementSibling?.querySelector("a")?.focus({ preventScroll: true });
    }
    panel.hidden = true;
    if (canSpeak) speechSynthesis.cancel();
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
