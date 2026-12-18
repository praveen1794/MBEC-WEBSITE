/* =========================================================
   MBEC – animations.js : AOS scroll animations, counters,
   hero slider and carousels (Swiper)
   Every feature degrades gracefully if a CDN fails to load.
   ========================================================= */
(function () {
  "use strict";
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- AOS scroll animations ---- */
  if (window.AOS) {
    AOS.init({ duration: 800, easing: "ease-out-cubic", once: true, offset: 60, disable: reduce });
  } else {
    document.querySelectorAll("[data-aos]").forEach((el) => el.removeAttribute("data-aos"));
  }

  /* ---- Animated counters: <span data-counter="18" data-suffix="+"> ---- */
  const counters = document.querySelectorAll("[data-counter]");
  const run = (el) => {
    const end = parseFloat(el.dataset.counter);
    const suffix = el.dataset.suffix ? `<span class="suffix">${el.dataset.suffix}</span>` : "";
    if (reduce) { el.innerHTML = end + suffix; return; }
    const dur = 1800, t0 = performance.now();
    const tick = (t) => {
      const p = Math.min((t - t0) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 4);
      el.innerHTML = Math.round(end * eased) + suffix;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } });
    }, { threshold: 0.5 });
    counters.forEach((c) => io.observe(c));
  } else counters.forEach(run);

  /* ---- Swiper carousels ---- */
  if (!window.Swiper) return;

  const hero = document.querySelector(".hero-swiper");
  if (hero) {
    new Swiper(hero, {
      loop: true,
      speed: 1100,
      effect: "fade",
      fadeEffect: { crossFade: true },
      autoplay: reduce ? false : { delay: 6000, disableOnInteraction: false, pauseOnMouseEnter: true },
      pagination: { el: ".hero .swiper-pagination", clickable: true },
      navigation: { nextEl: ".hero-next", prevEl: ".hero-prev" },
      keyboard: { enabled: true },
      a11y: { prevSlideMessage: "Previous slide", nextSlideMessage: "Next slide" },
      on: {
        slideChangeTransitionStart() {
          // replay the hero text animation on each slide
          hero.querySelectorAll(".swiper-slide-active [data-hero-anim]").forEach((el, i) => {
            el.style.animation = "none"; void el.offsetWidth;
            el.style.animation = `heroIn .9s ${0.15 + i * 0.12}s both cubic-bezier(.2,.7,.2,1)`;
          });
        },
      },
    });
  }

  const testi = document.querySelector(".testi-swiper");
  if (testi) {
    new Swiper(testi, {
      loop: true, speed: 700, spaceBetween: 24, grabCursor: true,
      autoplay: reduce ? false : { delay: 5000, disableOnInteraction: false },
      pagination: { el: ".testi-swiper .swiper-pagination", clickable: true },
      breakpoints: { 0: { slidesPerView: 1 }, 768: { slidesPerView: 2 }, 1200: { slidesPerView: 3 } },
    });
  }
})();

/* keyframes used by the hero text replay */
(function () {
  const s = document.createElement("style");
  s.textContent = "@keyframes heroIn{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}";
  document.head.appendChild(s);
})();
