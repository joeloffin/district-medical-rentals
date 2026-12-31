(function () {
  const form = document.getElementById("rental-form");
  const status = document.getElementById("form-status");
  if (!form || !status) return;

  const itemLabels = {
    "medical-grade-lift-chair": "Medical-grade lift chair",
    "electronic-medical-bed": "Electronic medical bed",
    both: "Both lift chair and bed",
    "sit-to-stand-lift": "Arjo Sara sit-to-stand lift",
    "sara-stedy": "Sara Stedy lift",
    bundle: "Two or more (10% off)",
    "not-sure": "Not sure — please text me",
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
      "Thank you. We received your request and will text you soon.";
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

  function postPartial(data) {
    const body = new URLSearchParams(partialFields(data));
    if (navigator.sendBeacon && navigator.sendBeacon(form.action, body)) return;
    fetch(form.action, {
      method: "POST",
      body: body.toString(),
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      keepalive: true,
    }).catch(function () {});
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
    postPartial(data);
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

(function () {
  const form = document.getElementById("delivery-form");
  const toggle = document.querySelector(".delivery-toggle");
  const status = document.getElementById("delivery-status");
  const follow = document.getElementById("delivery-follow");
  const ask = document.getElementById("delivery-ask");
  if (!form || !toggle || !status || !follow || !ask) return;

  const partialKey = "dmr-delivery-partial-sent";
  const deliveryZips = "200012000220003200042000520006200072000820009200102001120012200152001620017200182001920020200242003220036200372004520052200572005920064201052010620109201102011120112201152011720119201202012120124201292013020132201352013620137201412014320144201472014820151201522015520158201642016520166201692017020171201752017620180201812018420186201872019020191201942019720198202042022020230202402024520250202602031720319203732038820390204082041520418204222042720431205102051520520205302053520540205422055120560205652056620591206012060220603206062060720608206092061120612206132061520616206172061820619206202062120622206232062420625206262062820629206302063220634206362063720639206402064520646206502065320656206572065820659206602066120662206642066720670206742067520676206772067820680206842068520686206872068820689206902069220693206952070120705207062070720708207102071120712207142071520716207202072120722207232072420732207332073520736207372074020742207432074420745207462074720748207512075420755207582075920762207632076420765207692077020771207722077420776207772077820779207812078220783207842078520794208122081420815208162081720818208322083320837208382083920841208422085020851208522085320854208552086020861208622086620868208712087220874208762087720878208792088020882208862088920892208942089520896208992090120902209032090420905209062091020912210012100521009210102101221013210142101521017210232102821029210302103121032210342103521036210372104021042210432104421045210462104721048210502105121052210532105421056210572106021061210712107421075210762107721078210822108421085210872109021093211022110421105211082111121113211142111721120211222112821130211312113221133211362114021144211462115221153211542115521156211572115821160211612116221163212012120221204212052120621207212082120921210212112121221213212142121521216212172121821219212202122121222212232122421225212262122721228212292123021231212332123421236212372123921240212442125021251212522128521286212872140121402214032140521409216012160721612216172161921620216232162421625216282162921632216362163821639216402164121644216472164921651216522165321654216552165721658216602166221663216652166621668216712167321676216792170121702217032170421705217102171121713217142171521716217172171821719217222172321727217332173421737217382174021742217462175021754217552175621757217582176221767217692177021771217732177421776217772177821779217802178121782217832178421787217882179021791217932179421795217972179822003220152202522026220272203022031220322203322035220392204122042220432204422046220602206622079221012210222124221252213422150221512215222153221722218022181221822219122192221932220122202222032220422205222062220722209222112221322214223012230222303223042230522306223072230822309223102231122312223142231522401224052240622407224082242722433224382244322448224852250822514225342253522538225422254622551225532255422556225672258022601226022260322610226112262022623226242262522627226302263722639226402264122642226432264422645226462265222654226552265622657226602266322664227012271222713227142271622718227202272422726227282272922733227342273522736227372274022741227422274622747227492281022815228242284222844228452284722853229232294222957229602296822972230052301523024230472305923069231022311123116231172314623192";
  let partialSent = false;
  let submitted = false;

  function digitCount(value) {
    return (value.match(/\d/g) || []).length;
  }

  function zipDigits(value) {
    return (value.match(/\d/g) || []).join("").slice(0, 5);
  }

  function deliversTo(zip) {
    const digits = zipDigits(zip);
    if (digits.length !== 5) return null;
    for (let i = 0; i < deliveryZips.length; i += 5) {
      if (deliveryZips.slice(i, i + 5) === digits) return true;
    }
    return false;
  }

  const yesMessage = "Yes, we can deliver to this zip code.";
  const outsideMessage =
    'Outside our usual area. <a href="sms:+12025256184">Text 202-525-6184</a> and we may still help.';

  function showZipAnswer(zip) {
    const inRange = deliversTo(zip);
    if (inRange === null) {
      follow.hidden = true;
      return false;
    }
    status.classList.remove("is-error");
    status.classList.toggle("is-yes", inRange);
    status.innerHTML = inRange ? yesMessage : outsideMessage;
    follow.hidden = !inRange;
    return true;
  }

  function snapshot() {
    return {
      name: form.name.value.trim(),
      phone: form.phone.value.trim(),
      zip: form.zip.value.trim(),
    };
  }

  function qualifies(data) {
    return digitCount(data.phone) >= 7;
  }

  function fingerprint(data) {
    return data.phone.replace(/\D/g, "");
  }

  function alreadySent(data) {
    try {
      return sessionStorage.getItem(partialKey) === fingerprint(data);
    } catch (error) {
      return false;
    }
  }

  function markSent(data) {
    partialSent = true;
    try {
      sessionStorage.setItem(partialKey, fingerprint(data));
    } catch (error) {
      /* storage can be blocked; the in-memory flag still prevents a second send */
    }
  }

  function postPartial(data) {
    const body = new URLSearchParams({
      _subject: "Unfinished delivery check — District Medical Rentals",
      _template: "table",
      _captcha: "false",
      lead_status: "Started the delivery check but did not send",
      name: data.name,
      phone: data.phone,
      zip: data.zip,
    });
    if (navigator.sendBeacon && navigator.sendBeacon(form.action, body)) return;
    fetch(form.action, {
      method: "POST",
      body: body.toString(),
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      keepalive: true,
    }).catch(function () {});
  }

  function sendPartial() {
    if (submitted || partialSent) return;
    const data = snapshot();
    if (!qualifies(data) || alreadySent(data)) {
      if (alreadySent(data)) partialSent = true;
      return;
    }
    markSent(data);
    postPartial(data);
  }

  if (/^https?:$/.test(window.location.protocol)) {
    let nextField = form.querySelector('input[name="_next"]');
    if (!nextField) {
      nextField = document.createElement("input");
      nextField.type = "hidden";
      nextField.name = "_next";
      form.appendChild(nextField);
    }
    nextField.value = window.location.href.split("#")[0].split("?")[0] + "?delivery=1";
  }

  const params = new URLSearchParams(window.location.search);
  if (params.get("delivery") === "1") {
    form.hidden = false;
    toggle.setAttribute("aria-expanded", "true");
    status.textContent = "Thanks. We’ll check your zip and text you.";
    if (window.history && window.history.replaceState) {
      window.history.replaceState({}, "", window.location.pathname);
    }
  }

  function setOpen(open) {
    form.hidden = !open;
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    if (!open) sendPartial();
  }

  toggle.addEventListener("click", function () {
    setOpen(form.hidden);
  });

  form.querySelector(".delivery-close").addEventListener("click", function () {
    setOpen(false);
  });

  document.addEventListener("click", function (event) {
    if (form.hidden) return;
    if (form.contains(event.target) || toggle.contains(event.target)) return;
    setOpen(false);
  });

  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") sendPartial();
  });
  window.addEventListener("pagehide", sendPartial);

  form.zip.addEventListener("input", function () {
    status.classList.remove("is-error");
    if (!showZipAnswer(form.zip.value)) {
      status.textContent = "";
      status.classList.remove("is-yes");
      follow.hidden = true;
    }
  });

  function postCheck(data) {
    const inRange = deliversTo(data.zip) === true;
    const body = new URLSearchParams({
      _subject: "Delivery check — District Medical Rentals",
      _template: "table",
      _captcha: "false",
      lead_status: inRange
        ? "Yes, we can deliver to this zip"
        : "Zip is outside the usual two-hour area",
      name: data.name,
      phone: data.phone,
      zip: data.zip,
    });
    if (navigator.sendBeacon && navigator.sendBeacon(form.action, body)) return;
    fetch(form.action, {
      method: "POST",
      body: body.toString(),
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      keepalive: true,
    }).catch(function () {});
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    status.classList.remove("is-error");
    const data = snapshot();
    if (!showZipAnswer(data.zip)) {
      status.classList.add("is-error");
      status.textContent = "Enter a 5-digit zip code.";
      return;
    }
    if (deliversTo(data.zip) !== true) return;
    if (!data.name || !qualifies(data)) {
      status.classList.add("is-error");
      status.classList.remove("is-yes");
      status.textContent = "Add your name and phone.";
      return;
    }
    submitted = true;
    partialSent = true;
    try {
      sessionStorage.setItem(partialKey, fingerprint(data));
    } catch (error) {
      /* a blocked store still leaves the in-memory flag set */
    }
    postCheck(data);
    follow.hidden = true;
    ask.hidden = true;
    form.classList.add("is-done");
    status.classList.add("is-yes");
    status.textContent = data.name + ", we hope you reach out to rent your recovery equipment!";
  });
})();

(function () {
  const form = document.getElementById("text-request");
  const status = document.getElementById("form-status");
  if (!form || !status) return;

  const equipmentBoxes = [
    document.getElementById("equip-lift"),
    document.getElementById("equip-patient"),
    document.getElementById("equip-bed"),
  ];
  const weeksValue = document.getElementById("weeks-value");
  const weeksMinus = document.getElementById("weeks-minus");
  const weeksPlus = document.getElementById("weeks-plus");
  const sendBtn = document.getElementById("send-request");
  const minWeeks = 2;
  const maxWeeks = 52;
  let weeks = 4;

  form.target = "text-request-frame";
  form.setAttribute("method", "post");
  form.method = "post";

  const params = new URLSearchParams(window.location.search);
  const item = params.get("item");
  if (item === "patient-lift" && equipmentBoxes[1]) equipmentBoxes[1].checked = true;
  if (item === "bed" && equipmentBoxes[2]) equipmentBoxes[2].checked = true;

  const chairNotes = {
    brown: 'would like to book "Brown Power Lift Recliner"',
    red: 'would like to book "Red Power Lift Recliner"',
    black: 'would like to book "Black Faux Leather Lift Chair"',
    "light-grey": 'would like to book "Light Grey Triple Motor Lift Chair"',
    blue: 'would like to book "Blue Triple Motor Lift Chair"',
  };
  const bedNotes = {
    invacare: 'would like to book "Invacare Fully Electric Hospital Bed"',
    medline: 'would like to book "Medline Semi Electric Hospital Bed"',
  };
  const liftNotes = {
    electronic: 'would like to book "Arjo Sara 3000 Sit-to-Stand Power Patient Lift"',
  };
  const chair = params.get("chair");
  const bed = params.get("bed");
  const lift = params.get("lift");
  if (chairNotes[chair] && form.limitations) form.limitations.value = chairNotes[chair];
  if (bedNotes[bed] && form.limitations) form.limitations.value = bedNotes[bed];
  if (liftNotes[lift] && form.limitations) form.limitations.value = liftNotes[lift];

  const today = new Date();
  const todayValue = [
    today.getFullYear(),
    String(today.getMonth() + 1).padStart(2, "0"),
    String(today.getDate()).padStart(2, "0"),
  ].join("-");
  form.need_date.value = todayValue;

  function clean(value) {
    return value.replace(/[\r\n]+/g, " ").replace(/\s+/g, " ").trim();
  }

  function emailOk(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  }

  function phoneOk(value) {
    return (value.match(/\d/g) || []).length >= 10;
  }

  function ready() {
    return (
      clean(form.name.value) &&
      phoneOk(clean(form.phone.value)) &&
      emailOk(clean(form.email.value)) &&
      clean(form.zip.value)
    );
  }

  function equipmentLine() {
    const picked = equipmentBoxes
      .filter(function (box) {
        return box && box.checked;
      })
      .map(function (box) {
        return box.value;
      });
    return picked.length ? picked.join(", ") : "Not selected";
  }

  function needLine() {
    const value = form.need_date.value;
    const parts = value.split("-");
    if (parts.length !== 3) return "as soon as you can";
    const date = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
    if (isNaN(date.getTime())) return "as soon as you can";
    return date.toLocaleDateString("en-US", { month: "long", day: "numeric", year: "numeric" });
  }

  function messageBody() {
    const lines = [
      "Hi, this is " + clean(form.name.value) + " in " + clean(form.zip.value) + ".",
      "Phone: " + clean(form.phone.value),
      "Email: " + clean(form.email.value),
      "Equipment: " + equipmentLine(),
      "How long: " + weeks + " weeks",
      "Need it: " + needLine(),
    ];
    const sleep = form.querySelector('input[name="sleep_choice"]:checked');
    if (sleep) lines.push("Sleep in the chair: " + sleep.value);
    const limitations = clean(form.limitations.value);
    if (limitations) lines.push("Notes: " + limitations);
    return lines.join("\n");
  }

  function renderWeeks() {
    weeksValue.textContent = weeks + " weeks";
    weeksMinus.disabled = weeks <= minWeeks;
    weeksPlus.disabled = weeks >= maxWeeks;
  }

  function refreshSend() {
    const canSend = ready();
    if (sendBtn) sendBtn.disabled = !canSend;
    form.classList.toggle("is-ready", canSend);
  }

  weeksMinus.addEventListener("click", function () {
    if (weeks > minWeeks) weeks -= 1;
    renderWeeks();
  });

  weeksPlus.addEventListener("click", function () {
    if (weeks < maxWeeks) weeks += 1;
    renderWeeks();
  });

  form.addEventListener("input", function () {
    status.classList.remove("is-error");
    refreshSend();
  });

  renderWeeks();
  refreshSend();

  function openText(body) {
    const link = document.createElement("a");
    link.href = "sms:+12025256184?&body=" + encodeURIComponent(body);
    document.body.appendChild(link);
    link.click();
    link.remove();
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    status.classList.remove("is-error");

    if (!ready()) {
      status.classList.add("is-error");
      status.textContent = "Please add your name, phone number, email, and zip code.";
      refreshSend();
      return;
    }

    const body = messageBody();
    form.equipment.value = equipmentLine();
    form.how_long.value = weeks + " weeks";
    form.need_it.value = needLine();
    form._replyto.value = clean(form.email.value);
    form.message.value = body;

    HTMLFormElement.prototype.submit.call(form);

    status.textContent =
      "Your request is sent. If Messages opened, send that text too. If it did not, we already have this.";
    openText(body);
  });
})();
