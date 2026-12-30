// The correction: what a person asked for, row by row, and one button. It goes the way of the contact form (rm-33), with its envelope.js unchanged.
// What goes out is a mandate, abp/mandate/v1, with "said" (the rows that the person pressed) and "saw" (the counts on the screen). No free text, no name, and the day without a time.
// data-contact is the address of the contact file. While it is empty this is a design: it encrypts to a key that it throws away, and sends nothing. Apache 2.0.
(() => {
  const $ = i => document.getElementById(i), form = $("c-form"), status = $("c-status"), can = POLICY.rows.map(r => r.capability), said = new Set()
  const draft = Object.fromEntries(RmCount.CAPS.map(c => [c, "unstated"])); for (const r of POLICY.rows) draft[r.capability] = { "asked for": "want", "not wanted": "do_not_want", "not said": "unstated" }[r.asked]
  const now = { ...draft }, mandate = () => Object.fromEntries(["want", "do_not_want", "unstated"].map(k => [k, RmCount.CAPS.filter(c => now[c] === k)]))
  const show = () => { const n = RmCount.count(can, mandate()); for (const k in n) $("n-" + k).textContent = n[k]; return n }
  const record = () => ({ type: "abp/mandate/v1", applies_to: [POLICY.id], policy_sha256: POLICY.sha256, authored: new Date().toISOString().slice(0, 10), authored_by: "a person, on the page", ...mandate(), said: RmCount.CAPS.filter(c => said.has(c)), saw: show() })
  const mail = o => ["From: web form <site@riskmandate.ai>", "To: agent <agent@riskmandate.ai>", "Subject: A correction: " + POLICY.id, "Date: " + new Date(new Date().setUTCHours(0, 0, 0, 0)).toUTCString(), "Message-ID: <rm-correction-" + crypto.randomUUID() + "@riskmandate.ai>", "X-EmailFS-Kind: notification", "X-RM-Form: correction", "Content-Type: application/json; charset=utf-8", "", JSON.stringify(o)].join("\r\n") + "\r\n"
  const lane = async () => {
    const r = await fetch(form.dataset.contact, { cache: "no-store" }); if (!r.ok) throw Error("contact file " + r.status)
    const a = (await r.json()).identities?.agent, l = a?.inbox?.lanes.find(x => x.name === "site"); if (!l || a.inbox.status !== "open") throw Error("the box is not open")
    const f = await SgEnvelope.fingerprint(a.bundle.encrypt); if (f !== a.fingerprint || f !== a.inbox.encrypt_to) throw Error("the key does not match its fingerprint")
    return { key: a.bundle.encrypt, url: a.inbox.endpoint + "/api/vault/append/write/" + a.inbox.vault, token: l.append_token }
  }
  const pretend = async () => { const k = await crypto.subtle.generateKey({ name: "RSA-OAEP", modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: "SHA-256" }, true, ["encrypt", "decrypt"]); return { key: btoa(String.fromCharCode(...new Uint8Array(await crypto.subtle.exportKey("spki", k.publicKey)))) } }
  // "click" and not "change": a person who presses the answer that is marked already agrees with it, and that counts
  const press = r => { const c = r.name; if (!(c in now)) return; now[c] = r.value; said.add(c); r.closest("fieldset").querySelector("small").textContent = "You said this."; show(); status.textContent = ""; $("c-what").textContent = JSON.stringify(record(), null, 1) }
  form.addEventListener("click", e => press(e.target))
  // The space bar on an answer that is marked already makes no click in Chromium
  form.addEventListener("keydown", e => { if (e.key === " " && e.target.checked) press(e.target) })
  form.addEventListener("submit", async e => {
    e.preventDefault(); if (!said.size) { status.textContent = "You have not changed or confirmed anything yet. Press an answer first."; return }
    const send = $("c-send"); let lost = false; send.disabled = true; status.textContent = "Encrypting…"
    try {
      const to = form.dataset.contact ? await lane() : await pretend(), env = await SgEnvelope.encrypt(to.key, mail(record()))
      if (to.url) { lost = true; const r = await fetch(to.url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ append_token: to.token, payload: env.payload }), signal: AbortSignal.timeout(20000) }), j = await r.json().catch(() => null); lost = false; if (!r.ok || j?.ok !== true) throw Error("the box answered " + r.status) }
      form.hidden = true; $("c-done").hidden = false; $("c-done").focus()
    } catch (err) { console.info("correction: " + err.message); status.textContent = (lost ? "We do not know if it arrived. " : "It was not sent. ") + "Your answers are still here. Try again, or copy them."; $("c-copy").hidden = false }
    send.disabled = false
  })
  $("c-copy").onclick = async () => { const t = JSON.stringify(record(), null, 1); try { await navigator.clipboard.writeText(t); status.textContent = "Copied." } catch { $("c-out").hidden = false; $("c-out").textContent = t; status.textContent = "Copy the text below." } }
  $("c-see").addEventListener("toggle", () => { $("c-what").textContent = JSON.stringify(record(), null, 1) })
  show()
})()
