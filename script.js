(function () {
  const form = document.getElementById("rental-form");
  const status = document.getElementById("form-status");
  if (!form || !status) return;

  const itemLabels = {
    "medical-grade-lift-chair": "Medical-grade lift chair",
    "electronic-medical-bed": "Electronic medical bed",
    both: "Both lift chair and bed",
    "not-sure": "Not sure — please call me",
  };

  const itemReadable = form.querySelector('input[name="rental_item"]');
  const submitBtn = form.querySelector('button[type="submit"]');

  form.setAttribute("method", "post");
  form.method = "post";

  if (/^https?:$/.test(window.location.protocol)) {
    let nextField = form.querySelector('input[name="_next"]');
    if (!nextField) {
      nextField = document.createElement("input");
      nextField.type = "hidden";
      nextField.name = "_next";
      form.appendChild(nextField);
    }
    nextField.value = window.location.href.split("#")[0].split("?")[0] + "?sent=1";
  }

  const params = new URLSearchParams(window.location.search);
  if (params.get("sent") === "1") {
    status.classList.remove("is-error");
    status.textContent =
      "Thank you. We received your request and will call you soon.";
    if (window.history && window.history.replaceState) {
      window.history.replaceState({}, "", window.location.pathname);
    }
  }

  const partialKey = "dmr-partial-sent";
  let partialTimer = null;
  let partialSent = false;
  let submitted = false;

  function digitCount(value) {
    return (value.match(/\d/g) || []).length;
  }

  function partialSnapshot() {
    const item = form.item.value;
    const option = form.item.options[form.item.selectedIndex];
    return {
      name: form.name.value.trim(),
      phone: form.phone.value.trim(),
      zip: form.zip.value.trim(),
      rental_item: item ? itemLabels[item] || (option && option.text) || item : "",
      notes: form.notes.value.trim(),
    };
  }

  function partialQualifies(data) {
    return digitCount(data.phone) >= 7;
  }

  function partialFingerprint(data) {
    return (data.name + "|" + data.phone.replace(/\D/g, "")).toLowerCase();
  }

  function partialAlreadySent(data) {
    try {
      return sessionStorage.getItem(partialKey) === partialFingerprint(data);
    } catch (error) {
      return false;
    }
  }

  function markPartialSent(data) {
    partialSent = true;
    try {
      sessionStorage.setItem(partialKey, partialFingerprint(data));
    } catch (error) {
      /* storage can be blocked; the in-memory flag still prevents a second send */
    }
  }

  function partialFields(data) {
    return {
      _subject: "Unfinished rental request — District Medical Rentals",
      _template: "table",
      _captcha: "false",
      lead_status: "Started the form but did not submit",
      name: data.name,
      phone: data.phone,
      zip: data.zip,
      rental_item: data.rental_item,
      notes: data.notes,
    };
  }

  function postPartialForm(data) {
    const frameName = "dmr-partial-lead";
    let frame = document.querySelector("iframe[name='" + frameName + "']");
    if (!frame) {
      frame = document.createElement("iframe");
      frame.name = frameName;
      frame.hidden = true;
      frame.setAttribute("aria-hidden", "true");
      frame.tabIndex = -1;
      document.body.appendChild(frame);
    }

    const ghost = document.createElement("form");
    ghost.method = "post";
    ghost.action = form.action;
    ghost.target = frameName;
    ghost.acceptCharset = "UTF-8";
    ghost.hidden = true;
    const fields = partialFields(data);
    Object.keys(fields).forEach(function (key) {
      const input = document.createElement("input");
      input.type = "hidden";
      input.name = key;
      input.value = fields[key];
      ghost.appendChild(input);
    });
    document.body.appendChild(ghost);
    ghost.submit();
  }

  function sendPartial() {
    if (submitted || partialSent) return;
    const data = partialSnapshot();
    if (!partialQualifies(data) || partialAlreadySent(data)) {
      if (partialAlreadySent(data)) partialSent = true;
      return;
    }
    markPartialSent(data);
    clearTimeout(partialTimer);
    postPartialForm(data);
  }

  function schedulePartial() {
    if (submitted || partialSent) return;
    const data = partialSnapshot();
    if (!partialQualifies(data) || partialAlreadySent(data)) return;
    clearTimeout(partialTimer);
    partialTimer = setTimeout(sendPartial, 20000);
  }

  form.addEventListener("input", schedulePartial);
  form.addEventListener("change", schedulePartial);

  function sendPartialOnLeave() {
    if (submitted || partialSent) return;
    clearTimeout(partialTimer);
    sendPartial();
  }

  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") sendPartialOnLeave();
  });
  window.addEventListener("pagehide", sendPartialOnLeave);

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    status.classList.remove("is-error");

    const name = form.name.value.trim();
    const phone = form.phone.value.trim();
    const zip = form.zip.value.trim();
    const item = form.item.value;

    if (!name || !phone || !zip || !item) {
      status.classList.add("is-error");
      status.textContent = "Please fill in every required field so we can reach you.";
      return;
    }

    submitted = true;
    clearTimeout(partialTimer);

    if (itemReadable) {
      itemReadable.value = itemLabels[item] || item;
    }

    if (submitBtn) {
      submitBtn.textContent = "Sending...";
    }
    status.textContent = "Sending your request...";

    HTMLFormElement.prototype.submit.call(form);
  });
})();
