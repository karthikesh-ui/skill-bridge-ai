const store={get:(k,d=null)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}},set:(k,v)=>localStorage.setItem(k,JSON.stringify(v))};
async function api(url,body){const r=await fetch(url,body===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});if(!r.ok)throw Error((await r.json()).error||'Request failed');return r.json()}
const $=s=>document.querySelector(s); const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const selected=()=>new URLSearchParams(location.search).get('id')||store.get('career');
const selectedCourse=()=>store.get('course:'+selected());
function choose(id){store.set('career',id);store.set('route',0);location.href='/career-details?id='+encodeURIComponent(id)}
function chooseCourse(careerId, courseId){store.set('career',careerId);store.set('course:'+careerId,courseId);store.set('route',0);location.href='/pathway'}
if($('#profileForm')){let form=$('#profileForm'),p=store.get('profile',{});for(const el of form.elements){if(el.name)el.type==='checkbox'?el.checked=!!p[el.name]:el.value=p[el.name]??el.value}form.onsubmit=e=>{e.preventDefault();let data={};for(const el of form.elements)if(el.name)data[el.name]=el.type==='checkbox'?el.checked:el.value;store.set('profile',data);$('#saved').textContent='Saved on this browser.'}}

/* Monochrome pencil-sketch tech & study SVG library */
const sketchIcons = [
  ['Open Book', '<path d="M2 5.5A3.5 3.5 0 0 1 5.5 2H12v18H5.5A3.5 3.5 0 0 0 2 22z"/><path d="M22 5.5A3.5 3.5 0 0 0 18.5 2H12v18h6.5A3.5 3.5 0 0 1 22 22z"/><path d="M5.5 7h3.5M5.5 11h3M15 7h3.5M15.5 11h3"/>'],
  ['Laptop Code', '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M2 20h20"/><path d="M9 8.5 7 10.5 9 12.5M15 8.5l2 2-2 2M12.8 8l-1.6 5"/>'],
  ['Graduation Cap', '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12.5v5c0 1.6 2.7 3 6 3s6-1.4 6-3v-5"/><path d="M20 11v6"/>'],
  ['Lightbulb', '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.8 10.6c.7.6 1.3 1.5 1.5 2.4h4.6c.2-.9.8-1.8 1.5-2.4A6 6 0 0 0 12 3z"/><path d="M12 9v4M10.5 10.5 12 9l1.5 1.5"/>'],
  ['Atom', '<circle cx="12" cy="12" r="1.6"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(35 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(-35 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(90 12 12)"/>'],
  ['Microchip', '<rect x="7" y="7" width="10" height="10" rx="1.8"/><rect x="10" y="10" width="4" height="4" rx=".6"/><path d="M9 4v3M12 4v3M15 4v3M9 17v3M12 17v3M15 17v3M4 9h3M4 12h3M4 15h3M17 9h3M17 12h3M17 15h3"/>'],
  ['Pencil & Ruler', '<path d="m14.5 4.5 5 5L8 21H3v-5L14.5 4.5z"/><path d="m12 7 5 5"/><path d="M4 15.5 8.5 20"/><path d="M3 7l4-4 14 14-4 4" stroke-dasharray="2 2.2"/>'],
  ['Science Flask', '<path d="M9 3h6M10 3v5.5L5.2 17.8A2 2 0 0 0 7 20.5h10a2 2 0 0 0 1.8-2.7L14 8.5V3"/><path d="M7.5 14.5h9"/>'],
  ['Geometry Compass', '<path d="M12 3v3"/><circle cx="12" cy="7.5" r="1.5"/><path d="M11 9 6 21M13 9l5 12"/><path d="M7.5 15.5a7 7 0 0 0 9 0"/>'],
  ['Cognition', '<path d="M9.5 20v-2.2a3.5 3.5 0 0 1-2.5-3.3V13l-1.5-.8 1.5-1.7A5.5 5.5 0 0 1 12.5 4c3.3 0 5.5 2.4 5.5 5.5 0 2.1-1.1 3.9-2.8 4.9V20"/><path d="M11 8.5a2 2 0 1 1 3 1.7c-.6.4-1 .9-1 1.6v.7"/><circle cx="13" cy="14.5" r=".6"/>'],
  ['Terminal', '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="m7.5 9.5 3 2.5-3 2.5"/><path d="M12.5 14.5h4"/>'],
  ['Eyeglasses', '<circle cx="7" cy="13" r="3.5"/><circle cx="17" cy="13" r="3.5"/><path d="M10.5 13a1.8 1.8 0 0 1 3 0M3.5 13 5 7.5M20.5 13 19 7.5"/>'],
  ['Rocket', '<path d="M12 3c3.5 2.5 5 6.5 5 10.5L14 16h-4l-3-2.5C7 9.5 8.5 5.5 12 3z"/><circle cx="12" cy="10" r="1.5"/><path d="M7 13.5 4 16v3l3.5-1.5M17 13.5 20 16v3l-3.5-1.5M10 19.5l2 2 2-2"/>'],
  ['Engineering Gear', '<circle cx="12" cy="12" r="3"/><path d="M12 3.5v2M12 18.5v2M3.5 12h2M18.5 12h2M6 6l1.5 1.5M16.5 16.5 18 18M18 6l-1.5 1.5M7.5 16.5 6 18"/><circle cx="12" cy="12" r="6.3" stroke-dasharray="3.2 2.4"/>'],
  ['Study Notebook', '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v18M12 8h4M12 12h4M12 16h2.5M3.5 7h3M3.5 12h3M3.5 17h3"/>'],
  ['Growth Chart', '<path d="M3.5 19.5h17M6.5 19.5v-5M10.5 19.5v-8M14.5 19.5v-6M18.5 19.5v-11"/><path d="m6 11 4.5-3.5 4 2.5 4.5-5"/>'],
  ['Network Globe', '<circle cx="12" cy="12" r="8.5"/><ellipse cx="12" cy="12" rx="3.8" ry="8.5"/><path d="M3.8 9.5h16.4M3.8 14.5h16.4"/>'],
  ['Idea Spark', '<path d="m12 3 1.7 5.3L19 10l-5.3 1.7L12 17l-1.7-5.3L5 10l5.3-1.7z"/><path d="M18.5 4.5v2M17.5 5.5h2M5.5 16.5v2M4.5 17.5h2"/>'],
  ['Calculator', '<rect x="5" y="3" width="14" height="18" rx="2"/><rect x="8" y="6" width="8" height="3.5" rx=".6"/><path d="M8.5 13h1M12 13h1M15.5 13h.5M8.5 16.5h1M12 16.5h1M15.5 16.5h.5"/>'],
  ['Research Lens', '<circle cx="10.5" cy="10.5" r="6.2"/><path d="m15.2 15.2 4.8 4.8"/><path d="M8.5 8.5a3 3 0 0 1 3.5-.5"/>']
];

function sketchSvg(label, paths, size = 40) {
  return `<svg viewBox="0 0 24 24" width="${size}" height="${size}" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths}</svg>`;
}

function shuffledIcons() {
  return [...sketchIcons].sort(() => Math.random() - 0.5);
}

function addSideRails() {
  if (document.querySelector('.side-rail')) return;
  const pool = shuffledIcons();
  const isNarrow = !!document.querySelector('main .narrow');
  const countPerSide = 8;

  const makeRail = (side, items, extraClass = '') => {
    const rail = document.createElement('aside');
    rail.className = `side-rail side-rail-${side}${extraClass ? ' ' + extraClass : ''}`;
    rail.setAttribute('aria-hidden', 'true');
    rail.innerHTML = items.map(([label, paths], idx) => {
      const dir = side === 'left' ? (idx % 2 === 0 ? -1 : 1) : (idx % 2 === 0 ? 1 : -1);
      const zigX = dir * (14 + (idx % 3) * 7);
      const tilt = (idx % 2 === 0 ? -1 : 1) * (9 + (idx % 4) * 3);
      const size = 34 + (idx % 3) * 5;
      const opacity = (0.17 + (idx % 3) * 0.04).toFixed(2);
      return `<span class="sketch-node" style="--zig-x:${zigX}px;--tilt:${tilt}deg;--sketch-op:${opacity}" title="${esc(label)}">${sketchSvg(label, paths, size)}</span>`;
    }).join('');
    document.body.append(rail);
  };

  makeRail('left', pool.slice(0, countPerSide), isNarrow ? 'side-rail-narrow' : '');
  makeRail('right', pool.slice(countPerSide, countPerSide * 2), isNarrow ? 'side-rail-narrow' : '');

  /* Fill open whitespace next to section headings, tips panels, and hero/intro blocks */
  const headingPool = shuffledIcons();
  let cursor = 0;
  document.querySelectorAll('main .section-heading').forEach((heading, idx) => {
    if (heading.querySelector('.section-sketch-cluster')) return;
    const cluster = document.createElement('div');
    cluster.className = 'section-sketch-cluster';
    cluster.setAttribute('aria-hidden', 'true');
    const pair = [0, 1, 2].map(offset => {
      const [label, paths] = headingPool[(cursor + offset) % headingPool.length];
      const tilt = (offset % 2 === 0 ? -14 : 13) + (idx % 2 === 0 ? 3 : -3);
      const zigY = offset % 2 === 0 ? -6 : 8;
      return `<span class="sketch-inline" style="--tilt:${tilt}deg;--zig-y:${zigY}px">${sketchSvg(label, paths, 32)}</span>`;
    }).join('');
    cursor += 3;
    cluster.innerHTML = pair;
    heading.append(cluster);
  });

  /* Add subtle monochrome corner sketches to open-space panels */
  const cornerTargets = document.querySelectorAll('.tips-panel, .career-intro, .pathway-actions, .bento > .card:first-child, .empty-state');
  cornerTargets.forEach((el, idx) => {
    if (el.querySelector('.sketch-corner')) return;
    const [label, paths] = headingPool[(cursor + idx) % headingPool.length];
    const corner = document.createElement('span');
    corner.className = 'sketch-corner';
    corner.setAttribute('aria-hidden', 'true');
    corner.style.setProperty('--tilt', idx % 2 === 0 ? '-15deg' : '15deg');
    corner.innerHTML = sketchSvg(label, paths, 56);
    el.append(corner);
  });

  /* On pages with top-level hero/intro headers (e.g., discovery, careers, dashboard, resources, roadmap), add a right-side floating sketch cluster in the header whitespace */
  const mainFirst = document.querySelector('main > section:first-child');
  if (mainFirst && !mainFirst.classList.contains('hero') && !mainFirst.classList.contains('pathway-page') && !mainFirst.classList.contains('narrow') && !mainFirst.querySelector('.header-sketch-cluster')) {
    const cluster = document.createElement('div');
    cluster.className = 'header-sketch-cluster';
    cluster.setAttribute('aria-hidden', 'true');
    cluster.innerHTML = [0, 1, 2, 3].map(i => {
      const [label, paths] = headingPool[(cursor + i) % headingPool.length];
      const zigX = (i % 2 === 0 ? -10 : 12);
      const tilt = (i % 2 === 0 ? -16 : 14);
      return `<span class="sketch-inline" style="--zig-x:${zigX}px;--tilt:${tilt}deg">${sketchSvg(label, paths, 36)}</span>`;
    }).join('');
    mainFirst.append(cluster);
  }
}

if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',addSideRails); else addSideRails();
