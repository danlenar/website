// Toy soldier gallery: search + filters over window.SOLDIERS (collection.js).
(() => {
  const ALL = (window.SOLDIERS || []).map((s, k) => ({ ...s, k }));
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fold = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
  const params = new URLSearchParams(location.hash.slice(1));
  for (const [id, field, all] of [['era', 'era', 'All eras'], ['army', 'army', 'All armies'], ['maker', 'maker', 'All makers']]) {
    const vals = [...new Set(ALL.map((s) => s[field]).filter(Boolean))].sort((a, b) => a.localeCompare(b));
    $(id).innerHTML = `<option value="">${all}</option>` + vals.map((v) => `<option>${esc(v)}</option>`).join('');
    $(id).value = params.get(id) || '';
    $(id).hidden = vals.length < 2;
    $(id).addEventListener('change', draw);
  }
  $('q').value = params.get('q') || '';
  $('q').addEventListener('input', draw);

  function card(s) {
    const meta = [s.scale, s.figures ? `${s.figures} figure${s.figures === 1 ? '' : 's'}` : '', s.year ? `since ${s.year}` : ''].filter(Boolean).join(' · ');
    const ph = s.photo ? `<img src="photos/${encodeURI(s.photo)}" alt="${esc(s.name)}" loading="lazy">` : '<img class="none" src="../img/wing.svg" alt="">';
    return `<article class="fig${s.example ? ' example' : ''}">
      <button class="ph" type="button" data-k="${s.k}" ${s.photo ? '' : 'disabled'} aria-label="Enlarge photo">${ph}</button>
      <div class="body"><h3>${esc(s.name)}</h3>
        <div class="meta">${esc([s.maker, meta].filter(Boolean).join(' · '))}</div>
        ${s.notes ? `<p class="meta">${esc(s.notes)}</p>` : ''}
        <div class="tags">${s.era ? `<span class="tag era">${esc(s.era)}</span>` : ''}${s.army ? `<span class="tag">${esc(s.army)}</span>` : ''}${s.example ? '<span class="tag">example</span>' : ''}</div>
      </div></article>`;
  }
  function draw() {
    const q = fold($('q').value.trim());
    const f = { era: $('era').value, army: $('army').value, maker: $('maker').value };
    const shown = ALL.filter((s) => (!f.era || s.era === f.era) && (!f.army || s.army === f.army) && (!f.maker || s.maker === f.maker)
      && (!q || fold([s.name, s.era, s.army, s.maker, s.notes, s.scale].join(' ')).includes(q)));
    const h = new URLSearchParams(Object.entries({ q: $('q').value.trim(), ...f }).filter(([, v]) => v));
    history.replaceState(null, '', h.toString() ? `#${h}` : location.pathname);
    $('count').textContent = `${shown.length} of ${ALL.length} ${ALL.length === 1 ? 'entry' : 'entries'}`;
    $('grid').innerHTML = shown.length ? shown.map(card).join('') : `<div class="empty">${ALL.length ? 'Nothing matches.' : 'No soldiers yet. Add them in soldiers/collection.js.'}</div>`;
  }
  $('grid').addEventListener('click', (e) => {
    const b = e.target.closest('.ph');
    if (!b || b.disabled) return;
    const s = ALL[Number(b.dataset.k)];
    $('lbimg').src = `photos/${encodeURI(s.photo)}`;
    $('lbimg').alt = s.name;
    $('lbcap').textContent = [s.name, s.maker, s.scale].filter(Boolean).join(' · ');
    $('lb').showModal();
  });
  draw();
})();
