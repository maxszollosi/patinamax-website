{
  const root = document.documentElement;
  const nav = document.getElementById('nav');
  const motion = root.classList.contains('motion') && window.gsap && window.ScrollTrigger;
  /* Pause animations (WCAG 2.2.2). Remembered for this visit. */
  let paused = false;
  try { paused = sessionStorage.getItem('pm-paused') === '1'; } catch (e) {}
  const pauseFns = [];
  const onPause = f => pauseFns.push(f);

  /* Videos: play only while on screen (saves battery and data). */
  const vids = [...document.querySelectorAll('video:not([data-topo])')];
  if (!motion) vids.forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  const vio = new IntersectionObserver(entries => entries.forEach(e => {
    if (!motion) return;
    const v = e.target;
    if (e.isIntersecting && !paused) { const p = v.play(); if (p) p.catch(() => {}); } else v.pause();
  }), { threshold: 0.2 });
  vids.forEach(v => vio.observe(v));

  /* First vs now: drag (or arrow keys) to compare the rope's first photo with today. */
  const cmp = document.getElementById('cmp');
  const range = document.getElementById('cmpRange');
  const setPos = v => cmp.style.setProperty('--pos', v + '%');
  range.addEventListener('input', () => setPos(range.value));

  /* Hero: the route draws up the wall; each pitch shows that part of the app on the phone. */
  {
    const hero = document.getElementById('dawn'), scene = document.getElementById('scene'), line = document.getElementById('rtLine'), marks = document.getElementById('rtMarks');
    const dot = document.getElementById('rtDot'), ring = document.getElementById('rtRing'), cap = document.getElementById('hcap');
    const labels = [...document.querySelectorAll('#pitches button')], pv = [...document.querySelectorAll('#hphone video')];
    const len = line.getTotalLength(), NS = 'http://www.w3.org/2000/svg', stops = [.2, .47, .74, 1];
    [.08, .14, .3, .38, .56, .65, .82, .91].forEach(t => { const p = line.getPointAtLength(len * t); const g = document.createElementNS(NS, 'g'); g.dataset.t = t;
      g.innerHTML = `<line class="bolt" x1="${p.x - 7}" y1="${p.y - 7}" x2="${p.x + 7}" y2="${p.y + 7}"/><line class="bolt" x1="${p.x - 7}" y1="${p.y + 7}" x2="${p.x + 7}" y2="${p.y - 7}"/>`; marks.appendChild(g); });
    stops.forEach(t => { const p = line.getPointAtLength(len * t); const g = document.createElementNS(NS, 'g'); g.dataset.t = t;
      g.innerHTML = `<circle class="anchor" cx="${p.x}" cy="${p.y}" r="9"/><circle class="anchor" cx="${p.x}" cy="${p.y}" r="3.5" style="fill:#fff"/>`; marks.appendChild(g); });
    labels.forEach((b, i) => { const p = line.getPointAtLength(len * stops[i]); b.style.left = (p.x / 1536 * 100) + '%'; b.style.top = (p.y / 864 * 100) + '%'; });
    const phoneBox = document.querySelector('.hphone');
    /* Fit the photo like object-fit: cover, then slide it so the route sits just left of the phone. */
    const fit = () => { const W = hero.clientWidth, H = hero.clientHeight, k = Math.max(W / 1536, H / 864), w = 1536 * k, h = 864 * k;
      let ox = (W - w) * .5;
      if (W < 861) ox = (W - w) * .74;
      else { const pl = phoneBox.getBoundingClientRect().left - hero.getBoundingClientRect().left; const want = pl - 70 - 1092 * k; if (want < ox) ox = Math.max(W - w, want); }
      scene.style.width = w + 'px'; scene.style.height = h + 'px'; scene.style.left = ox + 'px'; scene.style.top = ((H - h) * .5) + 'px'; };
    fit(); addEventListener('resize', fit);
    let cur = 0, raf = 0, timer = 0, pos = 0, visible = true;
    const place = t => { const p = line.getPointAtLength(len * t); [dot, ring].forEach(c => { c.setAttribute('cx', p.x); c.setAttribute('cy', p.y); }); pos = t; };
    const playCur = () => { const v = pv[cur]; if (!visible || paused) return; try { v.preload = 'auto'; } catch (e) {} const q = v.play(); if (q) q.catch(() => {}); };
    const pick = i => { if (i === cur && pv[i].classList.contains('on')) return; cur = i;
      labels.forEach((b, j) => b.classList.toggle('on', j === i));
      pv.forEach((v, j) => { if (j === i) { v.classList.add('on'); try { v.currentTime = 0; } catch (e) {} playCur(); } else { v.classList.remove('on'); setTimeout(() => { if (j !== cur) v.pause(); }, 500); } });
      cap.textContent = labels[i].textContent; };
    let shown = 0;
    const reveal = t => { if (t <= shown) return; shown = t; line.style.strokeDashoffset = len * (1 - t);
      marks.querySelectorAll('g').forEach(g => { if (+g.dataset.t <= t + .002) g.style.opacity = 1; }); };
    const travel = (to, dur, done) => { const from = pos, t0 = performance.now(); ring.classList.remove('go');
      const step = n => { const k = Math.min(1, (n - t0) / dur), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; const t = from + (to - from) * e; place(t); reveal(t);
        if (k < 1) raf = requestAnimationFrame(step); else { ring.classList.add('go'); if (done) done(); } };
      raf = requestAnimationFrame(step); };
    /* Climb pitch by pitch: arrive, show that screen, stay a while, climb on. After the anchor, lower off and start again. */
    const DWELL = 5200;
    const arrive = i => { labels[i].classList.add('seen'); pick(i); clearTimeout(timer); timer = setTimeout(() => next(i), DWELL); };
    const next = i => { if (!visible || paused) { timer = setTimeout(() => next(i), 1000); return; }
      const n = (i + 1) % stops.length; travel(stops[n], n === 0 ? 1800 : 1500, () => arrive(n)); };
    labels.forEach((b, i) => b.addEventListener('click', () => { cancelAnimationFrame(raf); clearTimeout(timer); travel(stops[i], 900, () => arrive(i)); }));
    new IntersectionObserver(es => es.forEach(e => { visible = e.isIntersecting; if (visible) playCur(); else pv.forEach(v => v.pause()); }), { threshold: .15 }).observe(hero);
    onPause(p => { if (p) pv.forEach(v => v.pause()); else playCur(); });
    const showAll = () => { line.style.strokeDasharray = 'none'; marks.querySelectorAll('g').forEach(g => g.style.opacity = 1); labels.forEach(b => b.classList.add('seen')); };
    window.pmTopo = {
      still() { showAll(); place(stops[0]); labels[0].classList.add('on'); pv.forEach(v => { v.removeAttribute('autoplay'); v.pause(); }); },
      run() { shown = 0; place(0); cur = -1; pick(0); travel(stops[0], 1400, () => arrive(0)); }
    };
    if (root.classList.contains('motion')) { line.style.strokeDasharray = len; line.style.strokeDashoffset = len; marks.querySelectorAll('g').forEach(g => g.style.opacity = 0); }
  }

  /* Closer look: a headlamp beam lights the dark photo. It follows the pointer, and drifts on its own when nobody is pointing. */
  {
    const sec = document.getElementById('closer'), beam = sec.querySelector('.beam');
    const still = !root.classList.contains('motion');
    let tx = .64, ty = .46, x = tx, y = ty, pointing = false, on = false, t = 0, last = 0;
    const set = () => { beam.style.setProperty('--x', (x * 100).toFixed(2) + '%'); beam.style.setProperty('--y', (y * 100).toFixed(2) + '%'); };
    if (!still) {
      sec.addEventListener('pointermove', e => { const r = beam.getBoundingClientRect(); tx = (e.clientX - r.left) / r.width; ty = (e.clientY - r.top) / r.height; pointing = true; last = performance.now(); });
      sec.addEventListener('pointerleave', () => { pointing = false; });
      const tick = n => { if (!on) return;
        if (!paused && (!pointing || n - last > 2500)) { t += .0045; tx = .6 + .2 * Math.sin(t * 2); ty = .5 + .18 * Math.sin(t * 3.1); }
        x += (tx - x) * .12; y += (ty - y) * .12; set(); requestAnimationFrame(tick); };
      new IntersectionObserver(es => es.forEach(e => { const was = on; on = e.isIntersecting; if (on && !was) requestAnimationFrame(tick); }), { threshold: 0 }).observe(sec);
    }
    set();
  }

  /* Pause button */
  {
    const btn = document.getElementById('motionBtn');
    const apply = () => {
      btn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      btn.setAttribute('aria-label', paused ? 'Play animations' : 'Pause animations');
      btn.title = paused ? 'Play animations' : 'Pause animations';
      if (paused) vids.forEach(v => v.pause());
      else vids.forEach(v => { const r = v.getBoundingClientRect(); if (motion && r.bottom > 0 && r.top < innerHeight) { const p = v.play(); if (p) p.catch(() => {}); } });
      pauseFns.forEach(f => f(paused));
    };
    btn.addEventListener('click', () => { paused = !paused; try { sessionStorage.setItem('pm-paused', paused ? '1' : '0'); } catch (e) {} apply(); });
    if (paused) apply(); else btn.title = 'Pause animations';
  }

  /* Nav: clear over photos, solid over chalk. */
  const dark = ['#dawn', '#age', '#closer', '#dusk'].map(id => document.querySelector(id));
  const navState = () => {
    const y = 34;
    const overDark = dark.some(s => { const r = s.getBoundingClientRect(); return r.top <= y && r.bottom > y; });
    nav.classList.toggle('solid', !overDark);
  };
  addEventListener('scroll', navState, { passive: true });
  addEventListener('resize', navState);
  navState();

  if (!motion) {
    document.getElementById('intro').remove();
    window.pmTopo && window.pmTopo.still();
  } else {
    gsap.registerPlugin(ScrollTrigger);

    /* Opening: the same mark-draws-in moment as the app's launch. Once per visit. */
    const intro = document.getElementById('intro');
    let seen = false;
    try { seen = sessionStorage.getItem('pm-intro') === '1'; } catch (e) {}
    const heroIn = () => {
      gsap.from('.topo-hero .scene > img', { scale: 1.08, duration: 2.6, ease: 'power2.out' });
      gsap.from('.topo-hero .h-xl', { y: 50, opacity: 0, duration: 1.2, ease: 'power4.out' });
      gsap.from('.topo-hero .sub, .topo-hero .herorow', { y: 26, opacity: 0, duration: 1, ease: 'power3.out', delay: .15, stagger: .1 });
      gsap.from('.hphone', { y: 120, opacity: 0, duration: 1.4, ease: 'power3.out', delay: .25 });
      setTimeout(() => window.pmTopo && window.pmTopo.run(), 700);
    };
    if (!seen) {
      intro.classList.add('on');
      const tl = gsap.timeline({ onComplete: () => { intro.remove(); try { sessionStorage.setItem('pm-intro', '1'); } catch (e) {} } });
      tl.from('#intro img', { y: 26, scale: .86, opacity: 0, duration: .6, ease: 'back.out(1.6)' })
        .from('#intro .word', { y: 18, opacity: 0, duration: .5, ease: 'power3.out' }, '-=.25')
        .from('#intro .line', { scaleX: 0, duration: .55, ease: 'power2.inOut' }, '-=.15')
        .to('#intro', { yPercent: -100, duration: .85, ease: 'power4.inOut' }, '+=.3')
        .add(heroIn, '-=.5');
      intro.addEventListener('click', () => tl.progress(1));
    } else {
      intro.remove();
      heroIn();
    }

    /* Gentle reveals as things come into view. */
    ScrollTrigger.batch('.fade', {
      start: 'top 88%',
      onEnter: b => gsap.to(b, { opacity: 1, y: 0, duration: 1, ease: 'power3.out', stagger: .1, overwrite: true })
    });

    /* Packing: the photo settles, then the crag check card slides up over it. */
    gsap.from('.stage2 .shot', { y: 50, opacity: 0, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: '#pack', start: 'top 75%' } });
    gsap.from('.stage2 .check', { y: 90, opacity: 0, duration: 1.1, ease: 'power3.out', delay: .2, scrollTrigger: { trigger: '#pack', start: 'top 75%' } });

    /* At the base: the phone frames the label, takes the picture, reads it. */
    const scanEl = document.getElementById('scan');
    const phoneVid = document.querySelector('.stage .phone.over video');
    const toPhone = () => {
      const a = scanEl.getBoundingClientRect(), b = phoneVid.getBoundingClientRect();
      return { x: (b.left + b.width / 2) - (a.left + a.width / 2), y: (b.top + b.height / 2) - (a.top + a.height / 2), scale: b.width / a.width };
    };
    let dest = { x: 0, y: 0, scale: .3 };
    const scanTl = gsap.timeline({ scrollTrigger: { trigger: '#scan', start: 'top 60%' } });
    scanTl.from('#scan', { y: 50, opacity: 0, duration: .9, ease: 'power3.out' })
      .from('.stage .phone.over', { y: 80, opacity: 0, duration: .9, ease: 'power3.out' }, .15)
      /* frame: brackets drop in wide, then lock onto the label */
      .fromTo('.lbl .vf', { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: .55, ease: 'back.out(2)', stagger: .04 }, .9)
      .to('.lbl .vf', { borderColor: '#F0B43C', duration: .15 }, 1.55)
      /* shutter */
      .to('.scan .flash', { opacity: .9, duration: .06, ease: 'none' }, 1.8)
      .to('.scan .flash', { opacity: 0, duration: .45, ease: 'power2.out' }, 1.86)
      .to('.lbl .vf', { opacity: 0, duration: .25 }, 1.86)
      /* the shot flies into the phone */
      .add(() => { dest = toPhone(); try { phoneVid.currentTime = 0; } catch (e) {} }, 1.86)
      .fromTo('.scan .snap', { opacity: 1, x: 0, y: 0, scale: 1 }, { x: () => dest.x, y: () => dest.y, scale: () => dest.scale, duration: .85, ease: 'power3.inOut', immediateRender: false }, 1.9)
      .to('.scan .snap', { opacity: 0, duration: .25 }, 2.6)
      /* reading: a line passes over the label, then each field lights up with its suggestion */
      .set('.lbl .sweep', { opacity: 1 }, 2.2)
      .fromTo('.lbl .sweep', { top: '0%' }, { top: '100%', duration: 1, ease: 'power1.inOut' }, 2.2)
      .to('.lbl .sweep', { opacity: 0, duration: .2 }, 3.2);
    const hits = gsap.utils.toArray('.lbl .hit'), chips = gsap.utils.toArray('.found .chip');
    gsap.set(chips, { opacity: 0, x: -24 });
    hits.forEach((h, i) => {
      scanTl.fromTo(h, { opacity: 0, scale: 1.15 }, { opacity: 1, scale: 1, duration: .3, ease: 'power2.out' }, 2.5 + i * .3);
      scanTl.to(chips[i], { opacity: 1, x: 0, duration: .45, ease: 'power3.out' }, 2.6 + i * .3);
    });
    scanTl.to(hits, { opacity: .45, duration: .5 }, '+=.6');

    /* First vs now: the divider glides across once, to show it can be dragged. */
    const pos = { v: 88 };
    setPos(88); range.value = 88;
    gsap.to(pos, { v: 50, duration: 1.8, ease: 'power3.inOut', onUpdate: () => { setPos(pos.v); range.value = Math.round(pos.v); },
      scrollTrigger: { trigger: '#age', start: 'top 45%' } });

    /* Parallax only where it belongs: full-bleed photos behind text. */
    ['#closer', '#dusk'].forEach(id => {
      gsap.fromTo(id + ' .bleed img', { yPercent: -7 }, { yPercent: 7, ease: 'none', scrollTrigger: { trigger: id, start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    gsap.matchMedia().add('(min-width: 861px)', () => {
      /* Closer look: the reminder card arrives like a notification. */
      gsap.fromTo('#remind', { y: 160, rotate: -4, opacity: 0 }, { y: 0, rotate: 0, opacity: 1, ease: 'power2.out', scrollTrigger: { trigger: '#closer', start: 'top 70%', end: 'center center', scrub: .8 } });
      /* Dusk: the headline settles as the light goes. */
      gsap.fromTo('.dusk .copy', { y: 60 }, { y: -30, ease: 'none', scrollTrigger: { trigger: '#dusk', start: 'top bottom', end: 'bottom top', scrub: true } });
    });
    gsap.matchMedia().add('(max-width: 860px)', () => {
      gsap.from('#remind', { y: 60, opacity: 0, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: '#remind', start: 'top 85%' } });
    });

    /* Hike out: the amber line draws, like the app's intro. */
    gsap.fromTo('#outLine', { scaleX: 0 }, { scaleX: 1, duration: 1.2, ease: 'power2.inOut', scrollTrigger: { trigger: '#out', start: 'top 70%' } });

    addEventListener('load', () => ScrollTrigger.refresh());
  }
}
