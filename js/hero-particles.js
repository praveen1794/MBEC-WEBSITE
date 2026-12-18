/* ==========================================================================
   MBEC – Homepage hero particle network (overlay only)
   Draws a transparent <canvas class="hero-particles"> on top of the existing
   hero slider. It never touches the banner images, text, buttons or layout:
   the canvas is absolutely positioned, has pointer-events: none and is
   aria-hidden. Particles drift, link to their neighbours and gather into a
   gold network around the cursor.
   - Pauses when the hero is off-screen or the tab is hidden
   - Fewer particles on tablets/phones, device-pixel-ratio capped at 2
   - prefers-reduced-motion: draws one still frame, no animation
   ========================================================================== */
(function () {
  "use strict";
  var canvas = document.querySelector(".hero .hero-particles");
  if (!canvas || !canvas.getContext) return;
  var hero = canvas.closest(".hero");
  var ctx = canvas.getContext("2d");

  var GOLD = "245,176,31";     // #F5B01F
  var WHITE = "255,255,255";

  var motionQuery = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  var reduced = !!(motionQuery && motionQuery.matches);

  var W = 0, H = 0, dpr = 1, particles = [], linkDist = 130, mouseDist = 190;
  var mouse = { x: -9999, y: -9999, active: false };
  var running = false, visible = true, rafId = 0, last = 0;

  function config() {
    var w = hero.clientWidth;
    if (w < 576)  return { count: 34, link: 95,  mouse: 130 };
    if (w < 992)  return { count: 55, link: 115, mouse: 160 };
    if (w < 1400) return { count: 85, link: 130, mouse: 190 };
    return { count: 105, link: 140, mouse: 210 };
  }

  function makeParticle() {
    var gold = Math.random() < 0.28;
    var speed = 0.12 + Math.random() * 0.28;
    var ang = Math.random() * Math.PI * 2;
    return {
      x: Math.random() * W, y: Math.random() * H,
      vx: Math.cos(ang) * speed, vy: Math.sin(ang) * speed,
      r: gold ? 1.4 + Math.random() * 1.4 : 0.9 + Math.random() * 1.3,
      c: gold ? GOLD : WHITE,
      a: gold ? 0.85 : 0.55 + Math.random() * 0.3,
      tw: Math.random() * Math.PI * 2          // twinkle phase
    };
  }

  function resize() {
    var rect = hero.getBoundingClientRect();
    W = Math.max(1, Math.round(rect.width));
    H = Math.max(1, Math.round(rect.height));
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var c = config();
    linkDist = c.link; mouseDist = c.mouse;
    if (particles.length > c.count) particles.length = c.count;
    while (particles.length < c.count) particles.push(makeParticle());
    particles.forEach(function (p) {               // keep everyone inside after a resize
      if (p.x > W) p.x = Math.random() * W;
      if (p.y > H) p.y = Math.random() * H;
    });
    if (!running) draw(0);
  }

  function step(dt) {
    for (var i = 0; i < particles.length; i++) {
      var p = particles[i];
      if (mouse.active) {                          // gentle pull towards the cursor
        var dx = mouse.x - p.x, dy = mouse.y - p.y, d2 = dx * dx + dy * dy;
        if (d2 < mouseDist * mouseDist && d2 > 400) {
          var d = Math.sqrt(d2), f = (1 - d / mouseDist) * 0.018;
          p.vx += (dx / d) * f; p.vy += (dy / d) * f;
        }
      }
      var sp = Math.sqrt(p.vx * p.vx + p.vy * p.vy), max = 0.9;
      if (sp > max) { p.vx *= max / sp; p.vy *= max / sp; }
      else if (sp < 0.08) { p.vx *= 1.05; p.vy *= 1.05; }
      p.vx *= 0.995; p.vy *= 0.995;               // slow return to calm drift
      p.x += p.vx * dt; p.y += p.vy * dt;
      if (p.x < -10) p.x = W + 10; else if (p.x > W + 10) p.x = -10;
      if (p.y < -10) p.y = H + 10; else if (p.y > H + 10) p.y = -10;
      p.tw += 0.02 * dt;
    }
  }

  function draw(t) {
    ctx.clearRect(0, 0, W, H);
    var i, j, p, q, dx, dy, d2, alpha, n = particles.length, ld2 = linkDist * linkDist;

    // particle-to-particle lines (light tint of the MBEC blue #203A72, fading with distance)
    ctx.lineWidth = 0.8;
    for (i = 0; i < n; i++) {
      p = particles[i];
      for (j = i + 1; j < n; j++) {
        q = particles[j];
        dx = p.x - q.x; dy = p.y - q.y; d2 = dx * dx + dy * dy;
        if (d2 < ld2) {
          alpha = (1 - Math.sqrt(d2) / linkDist) * 0.32;
          ctx.strokeStyle = "rgba(" + ((p.c === GOLD && q.c === GOLD) ? GOLD : "190,205,235") + "," + alpha.toFixed(3) + ")";
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
        }
      }
    }

    // cursor network (gold lines from the pointer to nearby particles)
    if (mouse.active) {
      ctx.lineWidth = 1;
      var md2 = mouseDist * mouseDist;
      for (i = 0; i < n; i++) {
        p = particles[i];
        dx = p.x - mouse.x; dy = p.y - mouse.y; d2 = dx * dx + dy * dy;
        if (d2 < md2) {
          alpha = (1 - Math.sqrt(d2) / mouseDist) * 0.75;
          ctx.strokeStyle = "rgba(" + GOLD + "," + alpha.toFixed(3) + ")";
          ctx.beginPath(); ctx.moveTo(mouse.x, mouse.y); ctx.lineTo(p.x, p.y); ctx.stroke();
        }
      }
      var g = ctx.createRadialGradient(mouse.x, mouse.y, 0, mouse.x, mouse.y, 26);
      g.addColorStop(0, "rgba(" + GOLD + ",0.35)"); g.addColorStop(1, "rgba(" + GOLD + ",0)");
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(mouse.x, mouse.y, 26, 0, Math.PI * 2); ctx.fill();
    }

    // glowing dots
    for (i = 0; i < n; i++) {
      p = particles[i];
      var a = p.a * (0.75 + 0.25 * Math.sin(p.tw));
      ctx.fillStyle = "rgba(" + p.c + "," + (a * 0.18).toFixed(3) + ")";     // soft halo
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 3.2, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "rgba(" + p.c + "," + a.toFixed(3) + ")";
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
    }
  }

  function loop(now) {
    if (!running) return;
    var dt = last ? Math.min((now - last) / 16.667, 3) : 1;   // frame-rate independent
    last = now;
    step(dt); draw(now);
    rafId = requestAnimationFrame(loop);
  }

  function start() {
    if (running || reduced || !visible || document.hidden) return;
    running = true; last = 0; rafId = requestAnimationFrame(loop);
  }
  function stop() { running = false; cancelAnimationFrame(rafId); }

  // pointer tracking on the hero itself (the canvas never receives events)
  function setMouse(e) {
    var r = hero.getBoundingClientRect();
    mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; mouse.active = true;
  }
  hero.addEventListener("pointermove", function (e) { if (e.pointerType !== "touch") setMouse(e); }, { passive: true });
  hero.addEventListener("pointerdown", function (e) { if (e.pointerType === "touch") setMouse(e); }, { passive: true });
  hero.addEventListener("pointerleave", function () { mouse.active = false; }, { passive: true });
  hero.addEventListener("pointerup", function (e) { if (e.pointerType === "touch") mouse.active = false; }, { passive: true });

  var resizeTimer;
  window.addEventListener("resize", function () { clearTimeout(resizeTimer); resizeTimer = setTimeout(resize, 150); }, { passive: true });
  document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      visible = entries[0].isIntersecting; visible ? start() : stop();
    }, { threshold: 0 }).observe(hero);
  }
  if (motionQuery) {
    var onMotion = function (e) { reduced = e.matches; reduced ? (stop(), draw(0)) : start(); };
    motionQuery.addEventListener ? motionQuery.addEventListener("change", onMotion) : motionQuery.addListener(onMotion);
  }

  resize();
  // start after the page has painted so the banner loads first
  if (document.readyState === "complete") start();
  else window.addEventListener("load", start, { once: true });
})();
