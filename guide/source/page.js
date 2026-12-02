const q = new URLSearchParams(location.search);
const MODE = q.get('mode') === 'bg' ? 'bg' : (q.get('mode') === 'live' ? 'live' : 'final');
document.body.classList.add(MODE === 'bg' ? 'bgmode' : MODE === 'final' ? 'final' : 'live');

function noise(alpha, value) {
  const c = document.createElement('canvas'); c.width = 1600; c.height = 900;
  const x = c.getContext('2d'); const d = x.createImageData(1600, 900);
  for (let i = 0; i < d.data.length; i += 4) {
    d.data[i] = d.data[i + 1] = d.data[i + 2] = value;
    d.data[i + 3] = Math.random() * alpha;
  }
  x.putImageData(d, 0, 0); return c.toDataURL();
}

document.querySelectorAll('.page').forEach(page => {
  const n = +page.dataset.page;
  if (q.has('page')) { document.body.classList.add('solo'); if (n !== +q.get('page')) return; page.classList.add('show'); }

  if (MODE === 'final') {
    page.style.backgroundImage = `url(bg/page-${String(n + 1).padStart(2, '0')}.jpg)`;
  } else {
    const cs = getComputedStyle(page);
    const bg = page.querySelector(':scope > .bg');
    page.querySelectorAll('.slab').forEach(slab => {
      const copy = bg.cloneNode(true);
      copy.style.cssText = `position:absolute;left:${-(slab.offsetLeft + 2)}px;top:${-(slab.offsetTop + 2)}px;width:1600px;height:900px;`;
      slab.querySelector('.frost').appendChild(copy);
    });
    const g = document.createElement('div'); g.className = 'grain';
    g.style.backgroundImage = `url(${noise(+cs.getPropertyValue('--grain-a'), +cs.getPropertyValue('--grain'))})`;
    page.appendChild(g);
  }

  const a = document.createElement('a'); a.className = 'credit'; a.href = LINKEDIN;
  a.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="4" fill="currentColor"/><path fill="var(--bg)" d="M5.5 9.5h3v9h-3zM7 4.8a1.75 1.75 0 1 1 0 3.5 1.75 1.75 0 0 1 0-3.5zM10.5 9.5h2.9v1.3c.4-.8 1.4-1.5 2.9-1.5 3 0 3.6 2 3.6 4.5v4.7h-3v-4.2c0-1 0-2.3-1.4-2.3s-1.6 1.1-1.6 2.2v4.3h-3z"/></svg>Luke Taplin';
  page.appendChild(a);

  const prog = page.querySelector('.prog');
  for (let i = 0; i < TOTAL; i++) {
    const t = document.createElement('i');
    if (i === n) t.className = 'now'; else if (i < n) t.className = 'done';
    prog.appendChild(t);
  }
});
