// ASTREIN Dreamina-Video V3 (26.11.2026). Laden: input#avjs + file_upload + (0,eval)(await avjs.files[0].text())
// Je Clip: Startbild per avff + AVff() auf „First frame“, dann AVgo(id). Klick nur bei Schalter an, Preis 0, nichts läuft im Hauptbereich.
window.AVP = {"F1": {"p": "SP-F1. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken shot, no cuts, starting exactly on the first frame. Outside a glass office tower: the rope-access technician in harness and white helmet is already pulling the squeegee down across the big window in the very first frame. 0-4 s: he finishes a long vertical stroke, the cleaned glass now mirrors blue sky and clouds sharply, a few drops run down. 4-8 s: he flicks the squeegee, wipes the lower edge of the pane with a cloth from his belt, then starts the next stroke right beside it. 8-12 s: he lowers himself half a metre on his rope with the descender and pulls another stroke on the next pane below. 12-15 s: the camera drifts slowly sideways along the facade, now the whole cleaned facade reflects the sky in one clean mirror, the ropes stay taut, he keeps working. Photorealistic, natural light, light neutral colours, people stay in frame and keep the same face, hands with five fingers, tools never disappear, no morphing, no brand logos, no text, no letters."}, "F2": {"p": "SP-F2. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken shot, no cuts, starting exactly on the first frame. Evening open-plan office, desk lamps, city lights outside: the female cleaner is already wiping the white desk with the blue microfibre cloth in the very first frame. 0-4 s: she finishes wiping the desk in long even strokes and straightens the keyboard. 4-8 s: she lifts the small waste bin from under the desk and empties it into the bag on her trolley, puts the bin back. 8-12 s: she pushes the office chair neatly under the desk and pushes her trolley one desk further. 12-15 s: she starts wiping the next desk; the camera glides slowly sideways along the row of clean, tidy desks. Photorealistic, natural light, light neutral colours, people stay in frame and keep the same face, hands with five fingers, tools never disappear, no morphing, no brand logos, no text, no letters."}, "F3": {"p": "SP-F3. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken shot, no cuts, starting exactly on the first frame. Seen from outside through the open glass entrance door of a residential building: the camera is already moving forward through the door in the very first frame while the female cleaner inside wet-mops the stone stairs with a flat mop. 0-5 s: the camera glides through the doorway into the bright entrance hall. 5-10 s: she mops the next step in a smooth figure-eight, the wet stone gleams, her trolley stands at the bottom of the stairs. 10-15 s: the camera rises slowly along the staircase past her towards the tall stair window full of daylight, the mopped steps shine. Photorealistic, natural light, light neutral colours, people stay in frame and keep the same face, hands with five fingers, tools never disappear, no morphing, no brand logos, no text, no letters."}, "F4": {"p": "SP-F4. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous unbroken shot, no cuts, starting exactly on the first frame. Winter dawn in the inner courtyard of a residential complex: fresh snow on lawn and hedges, a worker in a light grey winter jacket with steel-blue details is already pushing a small snow blower along the paved path in the very first frame, snow spraying to the side. 0-5 s: he clears a clean black strip of path. 5-10 s: a colleague behind him pushes a spreader cart and scatters grit on the cleared path. 10-15 s: the camera rises slowly and shows the whole courtyard with all paths cleared and gritted, warm lights in the windows, first residents leaving safely. Photorealistic, natural light, light neutral colours, people stay in frame and keep the same face, hands with five fingers, tools never disappear, no morphing, no brand logos, no text, no letters."}};
window.AVgrp = () => [...document.querySelectorAll('div')].find(d => d.offsetParent && /^reference-group-[A-Za-z0-9]+$/.test(d.classList[0] || '') && !/last-frame/.test(d.className) && !d.closest('[class*=record-]') && d.getBoundingClientRect().top > innerHeight * 0.45);
window.AVrmAll = () => [...document.querySelectorAll('button[aria-label*="Remove"],div[aria-label*="Remove"]')].filter(e => e.offsetParent && !e.closest('[class*=record-]') && e.getBoundingClientRect().top > innerHeight * 0.45 && /Reference|Remove/.test(e.getAttribute('aria-label')));
window.AVlog = window.AVlog || [];
window.AVsleep = ms => new Promise(r => setTimeout(r, ms));
window.AVset = (t) => { const ta = [...document.querySelectorAll('textarea')].find(e => e.offsetParent); if (!ta) return 'NOTA'; const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set; set.call(ta, ''); ta.dispatchEvent(new Event('input', { bubbles: true })); set.call(ta, t); ta.dispatchEvent(new Event('input', { bubbles: true })); return ta.value.length; };
window.AVbar = () => { const sw = [...document.querySelectorAll('[role=switch]')].find(e => e.offsetParent); if (!sw) return null; let c = sw; while (c && !/Seedance/.test(c.innerText)) c = c.parentElement; if (!c) return null; const t = c.innerText.replace(/\s+/g, ' ').trim(); return { sw, c, t, price: (t.split('Unlimited')[1] || '').trim().split(' ')[0] }; };
window.AVrej = () => (document.body.innerText.match(/run up to 1 generation/gi) || []).length;
window.AVrunning = () => [...document.querySelectorAll('*')].some(e => e.children.length === 0 && e.getBoundingClientRect().left > 400 && (/(Generating|Waiting in queue|High demand)/i.test(e.textContent || '') || /^\d{1,2}%$/.test((e.textContent || '').trim())));
window.AVhasFF = () => AVrmAll().length;
window.AVff = async () => { AVrmAll().forEach(e => e.click()); await AVsleep(800);
  const f = avff.files[0]; const dt = new DataTransfer(); dt.items.add(f); const grp = AVgrp(); const el = grp && (grp.querySelector('[class*=reference-upload]') || grp);
  for (const t of ['dragenter', 'dragover', 'drop']) el.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true })); await AVsleep(5000); return AVhasFF(); };
window.AVgo = async (id) => {
  if (AVrunning()) return 'RUNNING'; if (AVhasFF() !== 1) return 'FF ' + AVhasFF();
  AVset(AVP[id].p); await AVsleep(1000);
  const b = AVbar(); if (!b) return 'NOBAR'; if (b.sw.getAttribute('aria-checked') !== 'true') return 'SWITCH-OFF'; if (!/720P/.test(b.t)) return 'RES ' + b.t; if (!/15s/.test(b.t)) return 'DUR ' + b.t; if (!/2\.5/.test(b.t)) return 'MODEL ' + b.t; if (b.price !== '0') return 'PRICE ' + b.price;
  const g = [...b.c.querySelectorAll('button')].filter(x => x.offsetParent).pop(); if (!g || g.disabled) return 'NOBUTTON';
  const n0 = AVrej(); g.click(); await AVsleep(45000);
  if (AVrej() > n0) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return 'BUSY'; }
  const r = AVrunning() ? 'SENT' : 'UNSURE'; AVlog.push(id + ' ' + r + ' ' + new Date().toLocaleTimeString()); return r; };
'AV geladen';
// Warteschlange: je Clip eigenes Datei-Feld avff_<ID> (vorher per file_upload füllen). Startet erst, wenn nichts mehr läuft.
window.AVffFrom = async (inp) => { AVrmAll().forEach(e => e.click()); await AVsleep(800);
  const f = inp.files[0]; const dt = new DataTransfer(); dt.items.add(f); const grp = AVgrp(); const el = grp && (grp.querySelector('[class*=reference-upload]') || grp);
  for (const t of ['dragenter', 'dragover', 'drop']) el.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true })); await AVsleep(6000); return AVhasFF(); };
window.AVq = async (ids) => { const run = Date.now(); window.AVqId = run; window.AVqLog = window.AVqLog || [];
  for (const id of ids) {
    if (AVlog.some(l => l.startsWith(id + ' SENT'))) continue;
    while (window.AVqId === run) {
      if (AVrunning()) { await AVsleep(60000); continue; }
      const inp = document.getElementById('avff_' + id); if (!inp || !inp.files[0]) { AVqLog.push(id + ' NOFILE'); break; }
      const n = await AVffFrom(inp); if (n !== 1) { AVqLog.push(id + ' FF' + n); await AVsleep(60000); continue; }
      const b = AVbar(); if (b && b.sw.getAttribute('aria-checked') !== 'true') { b.sw.click(); await AVsleep(1500); }
      const r = await AVgo(id); AVqLog.push(new Date().toLocaleTimeString() + ' ' + id + ' ' + r);
      if (r === 'SENT' || r === 'UNSURE') break;
      await AVsleep(180000);
    }
    if (window.AVqId !== run) return 'replaced';
  }
  return 'all sent'; };

window.AVffOk = () => { const g = AVgrp(); const r = AVrmAll(); return r.length === 1 && g && g.contains(r[0]); };
'SP AV geladen ' + Object.keys(AVP).join(',');
