// Run with node test_contact.js. No network or real email is used.
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const code = fs.readFileSync("docs/kontakt-producenta.js", "utf8");
(async () => {
  const handlers = {};
  const button = { disabled: false, textContent: "Wyślij" };
  const status = { textContent: "" };
  const elements = {
    phone: { value: "", focus() {} }, email: { value: "", focus() {} }
  };
  const form = {
    elements, dataset: { manufacturer: "BOVONE Szkło" },
    addEventListener(name, fn) { handlers[name] = fn; },
    querySelector() { return button; },
    reportValidity() { return true; },
    reset() { elements.phone.value = elements.email.value = ""; }
  };
  const audio = { addEventListener() {} };
  const panel = {
    querySelector(selector) {
      if (selector === "form") return form;
      if (selector === '[role="status"]') return status;
      return audio;
    },
    addEventListener() {}
  };
  const requests = [];
  let resolveResponse, rejectResponse;
  vm.runInNewContext(code, {
    document: { getElementById() { return panel; } },
    window: { addEventListener() {}, setTimeout() { return 1; }, clearTimeout() {} },
    Audio: class { addEventListener() {} },
    AbortController,
    fetch(url, options) {
      requests.push({url, options});
      return new Promise((resolve, reject) => {
        resolveResponse = resolve; rejectResponse = reject;
      });
    }
  });
  const submit = () => handlers.submit({preventDefault() {}});
  await submit();
  assert.match(status.textContent, /Podaj numer/);
  elements.phone.value = "abc";
  await submit();
  assert.match(status.textContent, /Sprawdź numer/);
  assert.equal(requests.length, 0);
  elements.phone.value = "";
  elements.email.value = "test@example.invalid";
  const first = submit();
  assert.equal(button.disabled, true);
  await submit();
  assert.equal(requests.length, 1);
  assert.equal(requests[0].url, "https://sklep.makrybo.pl/italpol-contact/index.php");
  assert.equal(requests[0].options.method, "POST");
  assert.equal(requests[0].options.headers["Content-Type"], "text/plain;charset=UTF-8");
  assert.deepEqual(JSON.parse(requests[0].options.body), {
    manufacturer: "BOVONE Szkło", phone: "", email: "test@example.invalid"
  });
  resolveResponse({ok: true, json: async () => ({ok: true})});
  await first;
  assert.match(status.textContent, /przyjęte do wysłania/);
  assert.equal(elements.email.value, "");
  assert.equal(button.disabled, false);
  elements.email.value = "test@example.invalid";
  const second = submit();
  resolveResponse({ok: false, json: async () => ({ok: false, message: "Błąd testowy"})});
  await second;
  assert.equal(status.textContent, "Błąd testowy");
  assert.equal(elements.email.value, "test@example.invalid");
  const third = submit();
  rejectResponse(new Error("network"));
  await third;
  assert.match(status.textContent, /Nie udało się potwierdzić/);
  assert.equal(button.disabled, false);
  assert.equal(elements.email.value, "test@example.invalid");
  console.log("Contact regression: OK");
})().catch(error => { console.error(error); process.exitCode = 1; });
