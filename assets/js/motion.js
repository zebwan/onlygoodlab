/* ==========================================================================
   Only Good Lab — motion engine
   A vanilla re-implementation of the behaviours the Arpeggio Framer template
   ships with. Framer drives appear animations from a JSON block of
   {initial, animate, transition} descriptors; the transitions are either
   tweens with a cubic-bezier, or springs given as {stiffness, damping, mass}
   or {bounce, duration}. We reproduce both by integrating the spring ODE and
   handing the sampled keyframes to the Web Animations API — the same thing
   Framer's optimised appear path does.
   ========================================================================== */
(() => {
  'use strict';

  document.documentElement.classList.add('js');

  const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (lo, hi, v) => Math.min(hi, Math.max(lo, v));

  /* ------------------------------------------------------------------ *
   * 1. Spring solver
   * ------------------------------------------------------------------ */

  /** Convert Framer's {bounce, duration} shorthand into physical constants. */
  function springConstants(t) {
    if (t.stiffness != null) {
      const mass = t.mass != null ? t.mass : 1;
      return { k: t.stiffness, c: t.damping != null ? t.damping : 10, m: mass };
    }
    // bounce 0 → critically damped; higher bounce → more overshoot.
    const zeta = clamp(0.05, 1, 1 - (t.bounce != null ? t.bounce : 0.25));
    const dur = clamp(0.01, 10, t.duration != null ? t.duration : 0.8);
    const w0 = 5.5 / dur;            // settles in ≈ `duration`
    return { k: w0 * w0, c: 2 * zeta * w0, m: 1 };
  }

  /**
   * Integrate x'' = (-k(x-1) - c·x') / m from x=0 toward x=1.
   * Returns progress samples at ~120 Hz plus the real duration in ms.
   */
  function springSamples(t) {
    const { k, c, m } = springConstants(t);
    const dt = 1 / 240;
    const out = [];
    let x = 0, v = 0, time = 0, settled = 0;
    const MAX = 10;
    while (time < MAX) {
      const a = (-k * (x - 1) - c * v) / m;
      v += a * dt;
      x += v * dt;
      time += dt;
      if (out.length === 0 || time - out[out.length - 1][0] >= 1 / 120) out.push([time, x]);
      // settled once it sits within 0.1% with negligible velocity
      if (Math.abs(1 - x) < 0.001 && Math.abs(v) < 0.01) { settled = time; break; }
    }
    if (!settled) settled = time;
    out.push([settled, 1]);
    return { samples: out, duration: settled * 1000 };
  }

  const bezier = e => `cubic-bezier(${e[0]},${e[1]},${e[2]},${e[3]})`;

  /** Build a transform string from a Framer-style value bag. */
  function transformOf(v) {
    const p = [];
    if (v.x) p.push(`translateX(${v.x}px)`);
    if (v.y) p.push(`translateY(${v.y}px)`);
    if (v.scale != null && v.scale !== 1) p.push(`scale(${v.scale})`);
    if (v.rotate) p.push(`rotate(${v.rotate}deg)`);
    if (v.skewX) p.push(`skewX(${v.skewX}deg)`);
    if (v.skewY) p.push(`skewY(${v.skewY}deg)`);
    return p.length ? p.join(' ') : 'none';
  }

  const lerp = (a, b, t) => a + (b - a) * t;

  /**
   * Animate `el` from `from` to its resting state using `transition`.
   * `from` accepts {opacity, x, y, scale, rotate, skewX, skewY}.
   */
  function animateFrom(el, from, transition) {
    const tr = transition || {};
    const delay = (tr.delay || 0) * 1000;

    if (REDUCED) { el.style.opacity = ''; el.style.transform = ''; return; }

    const rest = { opacity: 1, x: 0, y: 0, scale: 1, rotate: 0, skewX: 0, skewY: 0 };
    const start = Object.assign({}, rest, from);

    let frames, duration, easing;

    if (tr.type === 'spring' || tr.stiffness != null || tr.bounce != null) {
      const { samples, duration: d } = springSamples(tr);
      duration = d;
      easing = 'linear';
      frames = samples.map(([time, p]) => {
        const v = {};
        for (const key in rest) v[key] = lerp(start[key], rest[key], p);
        return { offset: clamp(0, 1, time / (d / 1000)), opacity: v.opacity, transform: transformOf(v) };
      });
    } else {
      duration = (tr.duration != null ? tr.duration : 0.6) * 1000;
      easing = Array.isArray(tr.ease) ? bezier(tr.ease) : (tr.ease || 'ease-out');
      frames = [
        { opacity: start.opacity, transform: transformOf(start) },
        { opacity: 1, transform: 'none' },
      ];
    }

    // Paint the initial state immediately so nothing flashes before the delay.
    el.style.opacity = String(start.opacity);
    el.style.transform = transformOf(start);

    const anim = el.animate(frames, { duration, delay, easing, fill: 'both' });
    anim.onfinish = () => {
      anim.cancel();
      el.style.opacity = '';
      el.style.transform = '';
      el.style.willChange = '';
    };
  }

  /* ------------------------------------------------------------------ *
   * 2. Appear-on-load  —  data-appear='{"y":100,"opacity":0.001}'
   *                       data-appear-t='{"type":"spring","stiffness":121,
   *                                       "damping":27,"mass":0.3,"delay":1}'
   * ------------------------------------------------------------------ */
  function runAppear(scope) {
    (scope || document).querySelectorAll('[data-appear]').forEach(el => {
      if (el.__appeared) return;
      el.__appeared = true;
      let from = {}, tr = {};
      try { from = JSON.parse(el.dataset.appear || '{}'); } catch (e) {}
      try { tr = JSON.parse(el.dataset.appearT || '{}'); } catch (e) {}
      animateFrom(el, from, tr);
    });
  }

  /* ------------------------------------------------------------------ *
   * 3. Reveal-on-scroll  —  data-reveal="up|fade|scale|left|right"
   *                         data-reveal-delay="0.15"  (seconds)
   *                         data-reveal-stagger="0.08" on a parent
   * ------------------------------------------------------------------ */
  const PRESETS = {
    up:    { from: { opacity: 0.001, y: 46 },        t: { type: 'spring', stiffness: 121, damping: 27, mass: 0.3 } },
    big:   { from: { opacity: 0.001, y: 110 },       t: { type: 'spring', stiffness: 121, damping: 27, mass: 0.3 } },
    fade:  { from: { opacity: 0.001 },               t: { type: 'tween', duration: 1.1, ease: [0.44, 0, 0.56, 1] } },
    scale: { from: { opacity: 0.001, scale: 0.92 },  t: { type: 'spring', bounce: 0.2, duration: 1.2 } },
    pop:   { from: { scale: 0.5 },                   t: { type: 'spring', bounce: 0, duration: 1.3 } },
    left:  { from: { opacity: 0.001, x: -90 },       t: { type: 'spring', stiffness: 121, damping: 27, mass: 0.3 } },
    right: { from: { opacity: 0.001, x: 90 },        t: { type: 'spring', stiffness: 121, damping: 27, mass: 0.3 } },
    zoom:  { from: { scale: 1.6 },                   t: { type: 'tween', duration: 2, ease: [0.5, 0.26, 0.31, 1.01] } },
  };

  function initReveals() {
    const items = [...document.querySelectorAll('[data-reveal]')];
    if (!items.length) return;

    // Parent-level stagger: assign each child an incremental delay.
    document.querySelectorAll('[data-reveal-stagger]').forEach(parent => {
      const step = parseFloat(parent.dataset.revealStagger) || 0.08;
      [...parent.querySelectorAll('[data-reveal]')].forEach((child, i) => {
        if (child.dataset.revealDelay == null) child.dataset.revealDelay = String(i * step);
      });
    });

    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        io.unobserve(el);
        const preset = PRESETS[el.dataset.reveal] || PRESETS.up;
        const t = Object.assign({}, preset.t, { delay: parseFloat(el.dataset.revealDelay) || 0 });
        el.classList.add('is-in');
        animateFrom(el, preset.from, t);
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });

    items.forEach(el => {
      // Seed the pre-reveal state so there is no flash before it scrolls in.
      const preset = PRESETS[el.dataset.reveal] || PRESETS.up;
      if (!REDUCED) {
        el.style.opacity = String(preset.from.opacity != null ? preset.from.opacity : 1);
        el.style.transform = transformOf(Object.assign({ x: 0, y: 0, scale: 1 }, preset.from));
      }
      io.observe(el);
    });
  }

  /* ------------------------------------------------------------------ *
   * 3b. Per-character text reveal  —  [data-split]
   *
   * The template's signature scroll-in for headings: each character is its own
   * inline-block span starting at opacity .001 / translateY(8px), revealed
   * left-to-right on a short stagger. Characters are grouped inside
   * white-space:nowrap word spans so a word can never break mid-reveal.
   * ------------------------------------------------------------------ */
  function splitText(el) {
    if (el.__split) return;
    el.__split = true;
    const src = el.textContent;
    el.textContent = '';
    const frag = document.createDocumentFragment();
    src.split(/(\s+)/).forEach(token => {
      if (!token) return;
      if (/^\s+$/.test(token)) { frag.appendChild(document.createTextNode(' ')); return; }
      const word = document.createElement('span');
      word.className = 'split__w';
      for (const ch of token) {
        const c = document.createElement('span');
        c.className = 'split__c';
        c.textContent = ch;
        word.appendChild(c);
      }
      frag.appendChild(word);
    });
    el.appendChild(frag);
  }

  function initSplit() {
    const els = [...document.querySelectorAll('[data-split]')];
    if (!els.length) return;
    els.forEach(splitText);

    if (REDUCED) {
      els.forEach(el => el.querySelectorAll('.split__c')
        .forEach(c => { c.style.opacity = '1'; c.style.transform = 'none'; }));
      return;
    }

    els.forEach(el => el.querySelectorAll('.split__c').forEach(c => {
      c.style.opacity = '0.001';
      c.style.transform = 'translateY(8px)';
    }));

    const io = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        io.unobserve(entry.target);
        const step = parseFloat(entry.target.dataset.splitStagger) || 0.016;  // 16ms
        const base = parseFloat(entry.target.dataset.splitDelay) || 0;
        entry.target.querySelectorAll('.split__c').forEach((c, i) => {
          c.animate(
            [{ opacity: 0.001, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }],
            { duration: 600, delay: (base + i * step) * 1000,
              easing: 'cubic-bezier(0.44,0,0.56,1)', fill: 'both' }
          ).onfinish = e => { e.target.cancel?.(); c.style.opacity = '1'; c.style.transform = 'none'; };
        });
      });
    }, { rootMargin: '0px 0px -14% 0px', threshold: 0.12 });

    els.forEach(el => io.observe(el));
  }

  /* ------------------------------------------------------------------ *
   * 3c. Dot-enlarge wipe  —  [data-wipe]
   *
   * The template turns its dark ground light without a hard seam: a circle
   * sits at the boundary and scales up as you scroll past it, covering the
   * viewport. The circle is 500px, bottom-aligned in a tall track, and scales
   * from 0 to whatever covers the diagonal.
   * ------------------------------------------------------------------ */
  function initWipe() {
    const wipes = [...document.querySelectorAll('[data-wipe]')];
    if (!wipes.length) return;

    function frame() {
      const vh = innerHeight, vw = innerWidth;
      const diag = Math.hypot(vw, vh);
      wipes.forEach(host => {
        const box = host.getBoundingClientRect();
        // The original starts this wipe a long way before its section arrives —
        // its circle lives in a 9000px track that overflows 7200px upward — so
        // the ground has already changed by the time the section's content is
        // on screen. Start at 1.8 viewports out and finish at 0.5, which lands
        // the reveal ahead of the copy instead of underneath it.
        const q = clamp(0, 8, (1.8 * vh - box.top) / (1.3 * vh));
        // Two phases. Up to q=1 the circle grows at a viewport-relative rate —
        // that is the dome you actually watch. Past q=1 it races ahead relative
        // to the SECTION's height, because a tall section (a narrow viewport
        // makes every section tall) needs a radius far larger than the viewport
        // diagonal before its bottom corners are covered.
        const base = diag * 0.62;
        const r = q <= 1 ? q * base
                         : base + (q - 1) * Math.max(box.height, vh) * 1.6;
        host.style.setProperty('--r', r.toFixed(1) + 'px');
      });
      requestAnimationFrame(frame);
    }
    if (REDUCED) {
      wipes.forEach(h => h.style.setProperty('--r', '400vmax'));
      return;
    }
    requestAnimationFrame(frame);
  }

  /* ------------------------------------------------------------------ *
   * 3d. Linear scroll bindings  —  [data-bind]
   *
   * The template's showcase runs three independent scroll bindings at once,
   * all strictly linear — no easing, no spring. Each names its own driver:
   *
   *   data-bind="page"   progress = scrollY / (docHeight - viewportHeight)
   *   data-bind="enter"  progress of THIS element travelling the viewport
   *   data-bind="track"  progress through the closest [data-bind-track] ancestor
   *
   * and its own output, e.g. data-bind-scale="0.7,3" or data-bind-x="350,0".
   *
   * The "page" driver matters: bind the showcase headline to its section
   * instead and it races through its range and reads wrong.
   * ------------------------------------------------------------------ */
  function initBind() {
    const els = [...document.querySelectorAll('[data-bind]')];
    if (!els.length) return;

    const pair = (el, name) => {
      const v = el.dataset[name];
      if (!v) return null;
      const [a, b] = v.split(',').map(parseFloat);
      return [a, b];
    };

    const specs = els.map(el => ({
      el,
      driver: el.dataset.bind,
      // some bindings only make sense with room to move — see data-bind-min
      minW: parseFloat(el.dataset.bindMin) || 0,
      // The showcase's media is a sibling of its track, not a descendant of it,
      // so fall back to the named track anywhere in the document.
      track: el.closest('[data-bind-track]')
             || document.querySelector(el.dataset.bindTrack || '[data-bind-track]'),
      scale: pair(el, 'bindScale'),
      x: pair(el, 'bindX'),
      y: pair(el, 'bindY'),
      opacity: pair(el, 'bindOpacity'),
    }));

    function progressFor(s, vh) {
      if (s.driver === 'page') {
        const max = document.documentElement.scrollHeight - vh;
        return max > 0 ? clamp(0, 1, scrollY / max) : 0;
      }
      if (s.driver === 'track' && s.track) {
        const r = s.track.getBoundingClientRect();
        const total = r.height - vh;
        return total > 0 ? clamp(0, 1, -r.top / total) : 0;
      }
      // "enter": 0 when the element's top hits the viewport bottom,
      // 1 when its bottom clears the viewport top.
      const r = s.el.getBoundingClientRect();
      const span = vh + r.height;
      return clamp(0, 1, (vh - r.top) / span);
    }

    function frame() {
      const vh = innerHeight, vw = innerWidth;
      specs.forEach(s => {
        if (s.minW && vw < s.minW) {
          // clear any transform we left behind on a wider viewport
          if (s.el.style.transform) s.el.style.transform = '';
          return;
        }
        const p = progressFor(s, vh);
        const t = [];
        if (s.x)     t.push(`translateX(${lerp(s.x[0], s.x[1], p).toFixed(2)}px)`);
        if (s.y)     t.push(`translateY(${lerp(s.y[0], s.y[1], p).toFixed(2)}px)`);
        if (s.scale) t.push(`scale(${lerp(s.scale[0], s.scale[1], p).toFixed(4)})`);
        if (t.length) s.el.style.transform = t.join(' ');
        if (s.opacity) s.el.style.opacity = lerp(s.opacity[0], s.opacity[1], p).toFixed(3);
      });
      requestAnimationFrame(frame);
    }
    if (!REDUCED) requestAnimationFrame(frame);
  }

  /* ------------------------------------------------------------------ *
   * 4. Scroll-scrub  —  a sticky child inside a tall track.
   *    data-scrub on the TRACK; the sticky pane is [data-scrub-pane].
   *    Children carry data-scrub-fx="fade-out|scale-down|rise|clip".
   * ------------------------------------------------------------------ */
  function initScrub() {
    const tracks = [...document.querySelectorAll('[data-scrub]')];
    if (!tracks.length) return;

    function frame() {
      const vh = innerHeight;
      tracks.forEach(track => {
        const r = track.getBoundingClientRect();
        const total = r.height - vh;
        if (total <= 0) return;
        const p = clamp(0, 1, -r.top / total);
        track.style.setProperty('--p', p.toFixed(4));
        track.querySelectorAll('[data-scrub-fx]').forEach(el => {
          const fx = el.dataset.scrubFx;
          const from = parseFloat(el.dataset.scrubFrom || '0');
          const to = parseFloat(el.dataset.scrubTo || '1');
          const local = clamp(0, 1, (p - from) / Math.max(0.0001, to - from));
          if (fx === 'fade-out')   el.style.opacity = String(1 - local);
          if (fx === 'fade-in')    el.style.opacity = String(local);
          if (fx === 'scale-down') el.style.transform = `scale(${1 - local * 0.14})`;
          if (fx === 'scale-up')   el.style.transform = `scale(${1 + local * 0.18})`;
          if (fx === 'rise')       el.style.transform = `translateY(${(1 - local) * 120}px)`;
          if (fx === 'parallax')   el.style.transform = `translateY(${local * -140}px)`;
          if (fx === 'clip')       el.style.clipPath  = `inset(${(1 - local) * 50}% 0% 0% 0%)`;
        });
      });
      raf = requestAnimationFrame(frame);
    }
    let raf = requestAnimationFrame(frame);
  }

  /* ------------------------------------------------------------------ *
   * 5. Marquee  —  [data-marquee] with data-speed (px/sec), data-dir
   *    Content is duplicated until it covers 2× the track, then translated.
   * ------------------------------------------------------------------ */
  function initMarquee() {
    document.querySelectorAll('[data-marquee]').forEach(track => {
      const lane = track.querySelector('[data-marquee-lane]') || track.firstElementChild;
      if (!lane) return;
      const speed = parseFloat(track.dataset.speed) || 60;
      const dir = track.dataset.dir === 'right' ? 1 : -1;
      const original = lane.innerHTML;

      let width = lane.scrollWidth;
      let guard = 0;
      while (width < track.offsetWidth * 2 && guard++ < 12) {
        lane.innerHTML += original;
        width = lane.scrollWidth;
      }
      const span = width / (guard + 1);

      let offset = 0, last = performance.now(), paused = false;
      if (track.dataset.pauseHover !== 'false') {
        track.addEventListener('mouseenter', () => { paused = true; });
        track.addEventListener('mouseleave', () => { paused = false; });
      }
      function step(now) {
        const dt = Math.min(64, now - last) / 1000; last = now;
        if (!paused && !REDUCED) offset += dir * speed * dt;
        if (offset <= -span) offset += span;
        if (offset >= 0 && dir === 1) offset -= span;
        lane.style.transform = `translate3d(${offset}px,0,0)`;
        requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }

  /* ------------------------------------------------------------------ *
   * 6. Counters  —  [data-count-to] counts up when scrolled into view.
   * ------------------------------------------------------------------ */
  function initCounters() {
    const els = [...document.querySelectorAll('[data-count-to]')];
    if (!els.length) return;
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        io.unobserve(e.target);
        const el = e.target;
        const to = parseFloat(el.dataset.countTo);
        const dur = (parseFloat(el.dataset.countDur) || 1.8) * 1000;
        const dec = parseInt(el.dataset.countDecimals || '0', 10);
        const pre = el.dataset.countPrefix || '';
        const suf = el.dataset.countSuffix || '';
        if (REDUCED) { el.textContent = pre + to.toFixed(dec) + suf; return; }
        const t0 = performance.now();
        (function tick(now) {
          const p = clamp(0, 1, (now - t0) / dur);
          const eased = 1 - Math.pow(1 - p, 3);       // easeOutCubic
          el.textContent = pre + (to * eased).toFixed(dec) + suf;
          if (p < 1) requestAnimationFrame(tick);
        })(t0);
      });
    }, { threshold: 0.4 });
    els.forEach(el => io.observe(el));
  }

  /* ------------------------------------------------------------------ *
   * 7. Menu overlay
   * ------------------------------------------------------------------ */
  function initMenu() {
    const toggle = document.querySelector('[data-menu-toggle]');
    const overlay = document.querySelector('[data-menu]');
    if (!toggle || !overlay) return;
    const links = [...overlay.querySelectorAll('[data-menu-link]')];

    // Measured open sequence:
    //   t=0     scrim height 1px -> 106.375vh, 0.7s cubic-bezier(.44,0,.56,1)
    //   t=0     burger morphs to the close variant, 0.3s
    //   t=0.25  studio column + link nav: blur(10px)->0, opacity 0->1, 0.5s
    //   t=0.30  the menu links, opacity 0->1, 0.4s each, 60ms stagger
    //   t=0.55  legal links, opacity 0->1, 0.4s
    const studio = overlay.querySelector('.menu__studio');
    const linkNav = overlay.querySelector('.menu__links');
    const legal = overlay.querySelector('.menu__legal');

    function open() {
      overlay.classList.add('is-open');
      overlay.setAttribute('aria-hidden', 'false');
      toggle.setAttribute('aria-expanded', 'true');
      toggle.classList.add('is-close');
      document.body.classList.add('is-locked');
      if (window.__lenis) window.__lenis.stop();
      if (REDUCED) return;

      [[studio, 250], [linkNav, 250]].forEach(([el, delay]) => {
        if (!el) return;
        el.animate([{ filter: 'blur(10px)', opacity: 0 }, { filter: 'blur(0px)', opacity: 1 }],
          { duration: 500, delay, easing: 'cubic-bezier(0.44,0,0.56,1)', fill: 'both' });
      });
      links.forEach((l, i) => {
        l.animate([{ opacity: 0 }, { opacity: 1 }],
          { duration: 400, delay: 300 + i * 60, easing: 'cubic-bezier(0.44,0,0.56,1)', fill: 'both' });
      });
      if (legal) legal.animate([{ opacity: 0 }, { opacity: 1 }],
        { duration: 400, delay: 550, easing: 'cubic-bezier(0.44,0,0.56,1)', fill: 'both' });
    }

    function close() {
      overlay.classList.remove('is-open');
      overlay.setAttribute('aria-hidden', 'true');
      toggle.setAttribute('aria-expanded', 'false');
      toggle.classList.remove('is-close');
      document.body.classList.remove('is-locked');
      if (window.__lenis) window.__lenis.start();
    }
    toggle.addEventListener('click', () =>
      overlay.classList.contains('is-open') ? close() : open());
    overlay.querySelectorAll('[data-menu-close]').forEach(b => b.addEventListener('click', close));
    overlay.querySelectorAll('a').forEach(a => a.addEventListener('click', close));
    addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  }

  /* ------------------------------------------------------------------ *
   * 8. Live clock — the menu overlay shows the studio's local time.
   * ------------------------------------------------------------------ */
  function initClock() {
    const els = [...document.querySelectorAll('[data-clock]')];
    if (!els.length) return;
    function tick() {
      els.forEach(el => {
        const tz = el.dataset.clock || 'Asia/Kuala_Lumpur';
        el.textContent = new Intl.DateTimeFormat('en-GB', {
          timeZone: tz, hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false,
        }).format(new Date());
      });
      setTimeout(tick, 1000);
    }
    tick();
  }

  /* ------------------------------------------------------------------ *
   * 9. Wordmark layer
   *
   * The nav bar itself never changes on scroll — no background, no shrink,
   * no hide. The only chrome that moves is the wordmark, which lives on its
   * own fixed layer: on the home page it starts "maximized", glued to the
   * bottom of the viewport across the full gutter width, then snaps up into
   * the bar at 118px once the hero has left. Every other page starts
   * minimized. A blurred bar rides in behind it.
   *
   * Because the wordmark is live text rather than an SVG, the morph animates
   * font-size and top in pixels (set here, eased in CSS) rather than scaling
   * a layer — downscaling text by 11x composites soft.
   * ------------------------------------------------------------------ */
  function initWordmark() {
    const layer = document.querySelector('[data-logolayer]');
    if (!layer) return;
    const wm = layer.querySelector('[data-wm]');
    const blur = document.querySelector('[data-navblur]');
    const canMaximize = layer.dataset.logolayer === 'maximized';

    let minimized = !canMaximize;

    function sizes() {
      const vw = innerWidth;
      const gutter = vw > 1100 ? 56 : vw > 720 ? 32 : 20;
      // maximized: fill gutter-to-gutter. 0.0764 is this face's width-per-char
      // ratio for "Only Good Lab" — measured, not guessed at.
      const maxSize = Math.min(190, (vw - gutter * 2) * 0.0764);
      const minSize = vw > 720 ? 19 : 17;
      return { maxSize, minSize };
    }

    function apply(instant) {
      const { maxSize, minSize } = sizes();
      if (instant) wm.style.transition = 'none';
      if (minimized) {
        wm.style.fontSize = minSize + 'px';
        wm.style.top = '20px';
      } else {
        wm.style.fontSize = maxSize + 'px';
        // baseline sits 24px off the bottom; .78 line-height on the slab
        wm.style.top = (innerHeight - maxSize * 0.78 - 24) + 'px';
      }
      if (blur) blur.style.opacity = minimized ? '1' : '0';
      layer.classList.toggle('is-min', minimized);
      if (instant) requestAnimationFrame(() => { wm.style.transition = ''; });
    }

    function onScroll() {
      if (!canMaximize) return;
      // hysteresis either side of the threshold so it cannot flicker
      const on = innerHeight - 70, off = innerHeight - 110;
      if (!minimized && scrollY > on) { minimized = true; apply(); }
      else if (minimized && scrollY < off) { minimized = false; apply(); }
    }

    apply(true);
    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', () => apply(true));
    onScroll();
  }

  /* ------------------------------------------------------------------ *
   * 9b. Page loader — ten columns that wipe upward off the page.
   * ------------------------------------------------------------------ */
  function initLoader() {
    const loader = document.querySelector('[data-loader]');
    if (!loader) return;
    const cols = [...loader.children];
    const done = () => { loader.remove(); document.documentElement.classList.remove('is-loading'); };
    if (REDUCED) { done(); return; }
    let left = cols.length;
    cols.forEach((c, i) => {
      const a = c.animate(
        [{ transform: 'scaleY(1)' }, { transform: 'scaleY(0)' }],
        { duration: 600, delay: 120 + i * 45, easing: 'cubic-bezier(0.44,0,0.56,1)', fill: 'forwards' }
      );
      a.onfinish = () => { if (--left === 0) done(); };
    });
    setTimeout(done, 2200);   // belt and braces — never trap the page
  }

  /* ------------------------------------------------------------------ *
   * 9c. Custom cursor — a dot that lerps after the pointer and swells
   *     over links. Skipped on touch and when a pointer is coarse.
   * ------------------------------------------------------------------ */
  function initCursor() {
    if (REDUCED || !matchMedia('(pointer: fine)').matches) return;
    const dot = document.createElement('div');
    dot.className = 'cursor';
    document.body.appendChild(dot);
    let x = innerWidth / 2, y = innerHeight / 2, tx = x, ty = y;
    // Stay hidden until the pointer actually moves, otherwise the dot sits
    // parked in the middle of the page on load.
    addEventListener('pointermove', e => {
      tx = e.clientX; ty = e.clientY;
      if (!dot.classList.contains('is-live')) { x = tx; y = ty; dot.classList.add('is-live'); }
    }, { passive: true });
    addEventListener('pointerdown', () => dot.classList.add('is-down'));
    addEventListener('pointerup', () => dot.classList.remove('is-down'));
    document.addEventListener('pointerover', e => {
      const hit = e.target.closest('a,button,[data-acc-head],input,select,textarea');
      dot.classList.toggle('is-big', !!hit);
    });
    (function tick() {
      x += (tx - x) * 0.15; y += (ty - y) * 0.15;
      dot.style.transform = `translate3d(${x}px,${y}px,0) translate(-50%,-50%)`;
      requestAnimationFrame(tick);
    })();
  }

  /* ------------------------------------------------------------------ *
   * 9d. Smooth scroll — Lenis, desktop only, matching the original's
   *     >=1200px gate. Lenis drives window scroll, so position:sticky
   *     keeps working (a transform-based scroller would break the pin).
   * ------------------------------------------------------------------ */
  function initSmoothScroll() {
    if (REDUCED || innerWidth < 1200 || typeof Lenis === 'undefined') return;
    const lenis = new Lenis({ lerp: 0.1, smoothWheel: true, syncTouch: false });
    window.__lenis = lenis;
    (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(0);
    document.querySelectorAll('a[href^="#"]').forEach(a => {
      a.addEventListener('click', ev => {
        const id = a.getAttribute('href');
        if (id.length < 2) return;
        const t = document.querySelector(id);
        if (!t) return;
        ev.preventDefault();
        lenis.scrollTo(t, { offset: -70 });
      });
    });
  }

  /* ------------------------------------------------------------------ *
   * 10. Accordion (FAQ)
   * ------------------------------------------------------------------ */
  function initAccordion() {
    document.querySelectorAll('[data-accordion]').forEach(group => {
      const items = [...group.querySelectorAll('[data-acc-item]')];
      items.forEach(item => {
        const head = item.querySelector('[data-acc-head]');
        const body = item.querySelector('[data-acc-body]');
        if (!head || !body) return;
        body.style.height = item.classList.contains('is-open') ? 'auto' : '0px';
        head.addEventListener('click', () => {
          const willOpen = !item.classList.contains('is-open');
          if (group.dataset.accordion !== 'multi') {
            items.forEach(other => {
              if (other === item) return;
              other.classList.remove('is-open');
              const ob = other.querySelector('[data-acc-body]');
              if (ob) { ob.style.height = ob.scrollHeight + 'px'; requestAnimationFrame(() => { ob.style.height = '0px'; }); }
            });
          }
          item.classList.toggle('is-open', willOpen);
          if (willOpen) {
            body.style.height = body.scrollHeight + 'px';
            body.addEventListener('transitionend', function done() {
              body.style.height = 'auto'; body.removeEventListener('transitionend', done);
            });
          } else {
            body.style.height = body.scrollHeight + 'px';
            requestAnimationFrame(() => { body.style.height = '0px'; });
          }
        });
      });
    });
  }

  /* ------------------------------------------------------------------ *
   * 11. Boot
   * ------------------------------------------------------------------ */
  /* Some browsers hold back muted autoplay until the element is nudged, and
     the loader overlay can delay the first play attempt. Ask again on boot. */
  function initVideo() {
    document.querySelectorAll('video[autoplay]').forEach(v => {
      v.muted = true;
      const go = () => { const p = v.play(); if (p) p.catch(() => {}); };
      go();
      v.addEventListener('loadeddata', go, { once: true });
      document.addEventListener('visibilitychange', () => { if (!document.hidden) go(); });
    });
  }

  /* ------------------------------------------------------------------ *
   * 9e. Work index filter — live search across title/client/discipline,
   *     ANDed with the category select. "Categories" is the all-pass option.
   * ------------------------------------------------------------------ */
  function initWorkFilter() {
    const host = document.querySelector('[data-workfilter]');
    if (!host) return;
    const search = host.querySelector('[data-work-search]');
    const cat = host.querySelector('[data-work-cat]');
    const items = [...document.querySelectorAll('[data-proj]')];
    const empty = document.querySelector('[data-work-empty]');

    function apply() {
      const q = (search.value || '').trim().toLowerCase();
      const c = cat.value === 'Categories' ? '' : cat.value.toLowerCase();
      let shown = 0;
      items.forEach(el => {
        const hay = `${el.dataset.title} ${el.dataset.client} ${el.dataset.disc}`;
        const ok = (!q || hay.includes(q)) && (!c || (el.dataset.cat || '') === c);
        el.hidden = !ok;
        if (ok) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
    }
    let t;
    search.addEventListener('input', () => { clearTimeout(t); t = setTimeout(apply, 140); });
    cat.addEventListener('change', apply);
  }


  /* ------------------------------------------------------------------ *
   * 9f. Work streams — tabs, in-view preview playback, and the video
   *     lightbox.
   *
   * Loading policy, which is what keeps the performance score intact:
   *   - grid previews are 6s silent clips with preload="none"; the src is
   *     only fetched once the card scrolls into view, and playback stops
   *     when it leaves, so at most a couple decode at a time
   *   - the full reel is never touched until the card is opened
   * ------------------------------------------------------------------ */
  function initWorkStreams() {
    const tabs = [...document.querySelectorAll('[data-worktab]')];
    const panels = [...document.querySelectorAll('[data-workpanel]')];

    if (tabs.length) {
      tabs.forEach(tab => tab.addEventListener('click', () => {
        const key = tab.dataset.worktab;
        tabs.forEach(t => t.classList.toggle('is-on', t === tab));
        panels.forEach(p => p.classList.toggle('is-on', p.dataset.workpanel === key));
        // previews in a hidden panel have no box, so re-evaluate on switch
        requestAnimationFrame(syncPreviews);
      }));
    }

    /* --- previews: load and play only while on screen ------------------ */
    const previews = [...document.querySelectorAll('.vidcard__prev')];
    function syncPreviews() {
      const vh = innerHeight;
      previews.forEach(v => {
        const r = v.getBoundingClientRect();
        const visible = r.height > 0 && r.bottom > -80 && r.top < vh + 80;
        if (visible) {
          if (!v.src) v.src = v.dataset.src || v.getAttribute('data-lazy') || v.src;
          if (v.paused && !REDUCED) { const p = v.play(); if (p) p.catch(() => {}); }
        } else if (!v.paused) {
          v.pause();
        }
      });
    }
    if (previews.length) {
      // move src to data-src first so preload="none" genuinely fetches nothing
      previews.forEach(v => {
        const src = v.getAttribute('src');
        if (src) { v.dataset.src = src; v.removeAttribute('src'); }
      });
      const io = new IntersectionObserver(entries => {
        entries.forEach(en => {
          const v = en.target;
          if (en.isIntersecting) {
            if (!v.getAttribute('src') && v.dataset.src) v.setAttribute('src', v.dataset.src);
            if (!REDUCED) { const p = v.play(); if (p) p.catch(() => {}); }
          } else if (!v.paused) v.pause();
        });
      }, { rootMargin: '120px 0px' });
      previews.forEach(v => io.observe(v));
    }

    /* --- lightbox ------------------------------------------------------ */
    const box = document.querySelector('[data-lightbox]');
    if (!box) return;
    // the shared assets folder, taken from this script's own address, so /v1/ works too
    const ASSETS = new URL('../', document.querySelector('script[src*="js/motion.js"]').src).href;
    const player = box.querySelector('[data-lightbox-video]');
    const cap = box.querySelector('[data-lightbox-cap]');
    let lastFocus = null;

    function open(card) {
      const slug = card.dataset.video;
      player.classList.toggle('is-wide', card.classList.contains('vidcard--wide'));
      player.poster = `${ASSETS}img/video/${slug}.webp`;
      player.src = `${ASSETS}video/${slug}.mp4`;      // first byte fetched here, not before
      cap.textContent = `${card.dataset.brand} — ${card.dataset.caption}`;
      box.hidden = false;
      document.body.classList.add('is-locked');
      if (window.__lenis) window.__lenis.stop();
      lastFocus = document.activeElement;
      const p = player.play(); if (p) p.catch(() => {});
      box.querySelector('[data-lightbox-close]').focus();
    }
    function close() {
      player.pause();
      player.removeAttribute('src');
      player.load();                                 // drop the buffer
      box.hidden = true;
      document.body.classList.remove('is-locked');
      if (window.__lenis) window.__lenis.start();
      if (lastFocus) lastFocus.focus();
    }
    document.querySelectorAll('[data-video]').forEach(card => {
      card.querySelector('.vidcard__play')?.addEventListener('click', () => open(card));
      card.querySelector('.vidcard__i')?.addEventListener('click', e => {
        if (!e.target.closest('.vidcard__play')) open(card);
      });
    });
    box.querySelector('[data-lightbox-close]').addEventListener('click', close);
    box.addEventListener('click', e => { if (e.target === box) close(); });
    addEventListener('keydown', e => { if (e.key === 'Escape' && !box.hidden) close(); });
  }

  function boot() {
    initVideo();
    initWorkStreams();
    initWorkFilter();
    initLoader();
    initSmoothScroll();
    initWordmark();
    initCursor();
    initMenu();
    initClock();
    initReveals();
    initSplit();
    initWipe();
    initBind();
    initScrub();
    initMarquee();
    initCounters();
    initAccordion();
    runAppear();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  // expose for page-level scripts
  window.OGL = { animateFrom, springSamples, runAppear, PRESETS };
})();
