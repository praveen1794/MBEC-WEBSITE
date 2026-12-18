/* =========================================================
   MBEC – gallery.js : GLightbox image viewer + category filter
   ========================================================= */
(function () {
  "use strict";

  /* Category filter: <div class="gallery-filter" data-gallery-filter="#grid"> */
  document.querySelectorAll("[data-gallery-filter]").forEach((bar) => {
    const grid = document.querySelector(bar.dataset.galleryFilter);
    if (!grid) return;
    bar.querySelectorAll("button").forEach((btn) =>
      btn.addEventListener("click", () => {
        bar.querySelectorAll("button").forEach((b) => { b.classList.remove("active"); b.setAttribute("aria-pressed", "false"); });
        btn.classList.add("active"); btn.setAttribute("aria-pressed", "true");
        const f = btn.dataset.filter;
        grid.querySelectorAll(".g-item").forEach((it) => it.classList.toggle("is-hidden", f !== "all" && it.dataset.group !== f));
        if (lightbox) lightbox.reload();
      })
    );
  });

  /* Lightbox */
  let lightbox = null;
  if (window.GLightbox) {
    lightbox = GLightbox({ selector: ".glightbox:not(.is-hidden)", touchNavigation: true, loop: true, zoomable: true });
  }
})();
