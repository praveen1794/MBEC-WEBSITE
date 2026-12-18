/* =========================================================
   MBEC – main.js : navigation, header, forms, utilities
   ========================================================= */
(function () {
  "use strict";
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* Page loader – shown only when the head script added html.show-loader
     (first page of a visit, or a reload). Hides once the page has loaded,
     never earlier than ~0.7 s (no flash) and never later than 4 s. */
  const root = document.documentElement;
  const loader = $(".preloader");
  const removeLoader = () => { root.classList.remove("show-loader"); const p = $(".preloader"); if (p) p.remove(); };
  if (loader && root.classList.contains("show-loader")) {
    let finished = false;
    const finish = () => {
      if (finished) return; finished = true;
      const wait = Math.max(0, 700 - performance.now());
      setTimeout(() => {
        loader.classList.add("is-done");                      // progress bar completes
        setTimeout(() => {
          loader.classList.add("hide");                        // fade out
          setTimeout(removeLoader, 600);
        }, 250);
      }, wait);
    };
    if (document.readyState === "complete") finish(); else window.addEventListener("load", finish, { once: true });
    setTimeout(finish, 4000); // safety net if a CDN or image is slow
  } else {
    removeLoader();
  }
  window.addEventListener("pageshow", (e) => { if (e.persisted) removeLoader(); }); // back/forward cache

  /* Sticky header shrink + back-to-top progress ring */
  const header = $(".site-header");
  const toTop = $(".back-to-top");
  const ring = toTop ? $("circle", toTop) : null;
  const onScroll = () => {
    const y = window.scrollY;
    if (header) header.classList.toggle("is-scrolled", y > 40);
    if (toTop) {
      toTop.classList.toggle("show", y > 500);
      const max = document.documentElement.scrollHeight - innerHeight;
      if (ring && max > 0) ring.style.strokeDashoffset = 145 - (145 * y) / max;
    }
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (toTop) toTop.addEventListener("click", () => scrollTo({ top: 0, behavior: "smooth" }));

  /* Active navigation from current page */
  const current = (location.pathname.split("/").pop() || "index.html").toLowerCase();
  $$(".navbar a[href]").forEach((a) => {
    const href = a.getAttribute("href").split("#")[0].toLowerCase();
    if (href && href === current) {
      a.classList.add("active");
      a.setAttribute("aria-current", "page");
      const parent = a.closest(".dropdown")?.querySelector(":scope > .nav-link");
      if (parent) parent.classList.add("active");
    }
  });

  /* Nested sub-menus on touch / mobile: toggle instead of navigating */
  $$(".dropdown-submenu > .dropdown-toggle").forEach((t) => {
    t.addEventListener("click", (e) => {
      if (innerWidth < 1200 || !matchMedia("(hover: hover)").matches) {
        e.preventDefault(); e.stopPropagation();
        const menu = t.nextElementSibling;
        menu.classList.toggle("show");
        t.setAttribute("aria-expanded", menu.classList.contains("show"));
      }
    });
  });

  /* On desktop hover-dropdowns, let the top-level link navigate */
  $$(".navbar .dropdown > .nav-link[data-href]").forEach((a) => {
    a.addEventListener("click", (e) => {
      if (innerWidth >= 1200 && matchMedia("(hover: hover)").matches) { e.preventDefault(); location.href = a.dataset.href; }
    });
  });

  /* Close mobile menu after choosing an in-page link */
  const collapse = $("#mainNav");
  $$("#mainNav .dropdown-item[href*='#'], #mainNav > ul > li > a.nav-link:not(.dropdown-toggle)").forEach((a) =>
    a.addEventListener("click", () => {
      if (collapse && collapse.classList.contains("show") && window.bootstrap) bootstrap.Collapse.getOrCreateInstance(collapse).hide();
    })
  );

  /* Sub-navigation scroll-spy (inner pages) */
  const subLinks = $$(".subnav .nav-link[href^='#']");
  if (subLinks.length && "IntersectionObserver" in window) {
    const map = new Map(subLinks.map((l) => [l.getAttribute("href").slice(1), l]));
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          subLinks.forEach((l) => l.classList.remove("active"));
          const l = map.get(en.target.id);
          if (l) { l.classList.add("active"); l.scrollIntoView({ block: "nearest", inline: "center" }); }
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    map.forEach((_, id) => { const s = document.getElementById(id); if (s) spy.observe(s); });
  }

  /* Forms: Bootstrap validation, consent required, friendly confirmation.
     Connect action="" to the approved backend (e.g. PHP mail handler on cPanel) before go-live. */
  $$("form.needs-validation").forEach((form) => {
    form.addEventListener("submit", (e) => {
      if (!form.checkValidity()) { e.preventDefault(); e.stopPropagation(); form.classList.add("was-validated"); return; }
      if (!form.getAttribute("action")) {
        e.preventDefault();
        const ok = $(".form-success", form);
        form.reset(); form.classList.remove("was-validated");
        if (ok) { ok.classList.remove("d-none"); ok.focus(); }
      }
    });
  });

  /* Simple text filter for tables and card lists: <input data-filter-target="#id"> */
  $$("[data-filter-target]").forEach((input) => {
    const target = $(input.dataset.filterTarget);
    if (!target) return;
    const items = () => $$("tbody tr, [data-filter-item]", target);
    input.addEventListener("input", () => {
      const q = input.value.trim().toLowerCase();
      items().forEach((el) => { el.style.display = !q || el.textContent.toLowerCase().includes(q) ? "" : "none"; });
    });
  });

  /* Category buttons: <div data-category-group="#list"><button data-category="x"> */
  $$("[data-category-group]").forEach((group) => {
    const list = $(group.dataset.categoryGroup);
    $$("button[data-category]", group).forEach((btn) =>
      btn.addEventListener("click", () => {
        $$("button", group).forEach((b) => { b.classList.remove("active"); b.setAttribute("aria-pressed", "false"); });
        btn.classList.add("active"); btn.setAttribute("aria-pressed", "true");
        const c = btn.dataset.category;
        $$("[data-cat]", list).forEach((el) => { el.style.display = c === "all" || el.dataset.cat === c ? "" : "none"; });
      })
    );
  });

  /* Map loads only on request (privacy) */
  $$("[data-load-map]").forEach((btn) =>
    btn.addEventListener("click", () => {
      const box = btn.closest(".map-frame");
      box.innerHTML = `<iframe src="${btn.dataset.loadMap}" title="Map showing the MBEC campus" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>`;
      box.style.padding = "0";
    })
  );

  /* Announcement ticker pause control */
  $$("[data-pause-target]").forEach((btn) =>
    btn.addEventListener("click", () => {
      const t = $(btn.dataset.pauseTarget);
      const paused = t.classList.toggle("paused");
      btn.setAttribute("aria-pressed", paused);
      btn.innerHTML = paused ? '<i class="fa-solid fa-play"></i><span class="visually-hidden">Resume</span>' : '<i class="fa-solid fa-pause"></i><span class="visually-hidden">Pause</span>';
    })
  );

  /* Footer year */
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
