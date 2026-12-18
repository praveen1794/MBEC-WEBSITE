/* =========================================================
   MBEC – faculty.js
   Loads department and faculty data from JSON (data/…) and renders:
   1. faculty cards on a department page:  <div data-faculty-dept="cse"></div>
   2. the faculty table on faculty-profile.html?dept=cse
   To update faculty, edit data/faculty/<slug>.json only – no HTML/JS changes needed.
   ========================================================= */
(function () {
  "use strict";

  const DATA = "data/departments.json";
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const initials = (n) => String(n || "").replace(/^(dr|mr|mrs|ms)\.?\s*/i, "").split(/[\s.]+/).filter(Boolean).slice(0, 2).map((w) => w[0]).join("").toUpperCase();
  const getJSON = (url) => fetch(url, { cache: "no-cache" }).then((r) => { if (!r.ok) throw new Error(r.status + " " + url); return r.json(); });

  // group order and labels
  function groupOf(f) {
    const d = String(f.designation || "").toLowerCase();
    if (String(f.role || "").toUpperCase() === "HOD" || /\bhod\b|head of/.test(d)) return "hod";
    if (d.includes("principal")) return "professor";
    if (/^professor|^prof\b|^\s*professor/.test(d) && !d.includes("assistant") && !d.includes("associate")) return "professor";
    if (d.includes("associate")) return "associate";
    if (d.includes("assistant")) return "assistant";
    return "other";
  }
  const GROUPS = [
    ["hod", "Head of the Department"],
    ["professor", "Professors"],
    ["associate", "Associate Professors"],
    ["assistant", "Assistant Professors"],
    ["other", "Faculty"],
  ];

  function photoHTML(f, cls) {
    const alt = `Photograph of ${esc(f.name)}`;
    const fallback = `<span class="fp-initials" aria-hidden="true">${esc(initials(f.name))}</span>`;
    if (!f.photo) return `<div class="${cls} no-photo">${fallback}</div>`;
    return `<div class="${cls}"><img src="${esc(f.photo)}" alt="${alt}" loading="lazy" width="480" height="600" onerror="this.parentNode.classList.add('no-photo');this.remove()">${fallback}</div>`;
  }

  function profileURL(slug, f) { return `faculty-profile.html?dept=${encodeURIComponent(slug)}#f-${f.sno}`; }

  function card(slug, f, featured) {
    const badge = f.role === "HOD" ? `<span class="fc-badge"><i class="fa-solid fa-star"></i> HOD</span>` : "";
    if (featured) {
      return `<a class="fac-feature" href="${profileURL(slug, f)}" aria-label="View faculty profile of ${esc(f.name)}">
        ${photoHTML(f, "fac-photo")}
        <div class="fac-feature-body">${badge}
          <span class="fac-group-label">Head of the Department</span>
          <h3>${esc(f.name)}</h3>
          <p class="fac-desig">${esc(f.designation)}</p>
          <p class="fac-dept"><i class="fa-solid fa-building-columns"></i>${esc(f.department)}</p>
          <span class="link-arrow">View profile <i class="fa-solid fa-arrow-right"></i></span>
        </div></a>`;
    }
    return `<a class="fac-card" href="${profileURL(slug, f)}" aria-label="View faculty profile of ${esc(f.name)}">
      ${photoHTML(f, "fac-photo")}${badge}
      <div class="fac-body"><h3>${esc(f.name)}</h3><p class="fac-desig">${esc(f.designation)}</p><p class="fac-dept">${esc(f.department)}</p></div></a>`;
  }

  /* ---------- 1. Department page ---------- */
  function renderDepartment(el) {
    const slug = el.dataset.facultyDept;
    el.innerHTML = `<div class="fac-loading"><span class="spinner-border spinner-border-sm"></span> Loading faculty…</div>`;
    getJSON(`data/faculty/${slug}.json`).then((data) => {
      const list = data.faculty || [];
      if (!list.length) {
        el.innerHTML = `<div class="fac-empty"><i class="fa-solid fa-user-clock"></i><p>Faculty details for this department will be published soon.</p></div>`;
        document.querySelectorAll("[data-hod-name]").forEach((n) => (n.textContent = "To be announced"));
        return;
      }
      const groups = {};
      list.forEach((f) => (groups[groupOf(f)] = groups[groupOf(f)] || []).push(f));
      let html = "";
      GROUPS.forEach(([key, label]) => {
        const g = groups[key];
        if (!g) return;
        if (key === "hod") { html += `<div class="fac-hod-wrap">${g.map((f) => card(slug, f, true)).join("")}</div>`; return; }
        const rowCls = key === "professor" ? "row-cols-1 row-cols-sm-2 row-cols-lg-3" : "row-cols-2 row-cols-md-3 row-cols-lg-4 row-cols-xl-5";
        html += `<div class="fac-group${key === "professor" ? " fac-group-senior" : ""}"><h3 class="fac-group-title">${label}<span>${g.length}</span></h3>
          <div class="row ${rowCls} g-3 g-md-4">${g.map((f) => `<div class="col">${card(slug, f, false)}</div>`).join("")}</div></div>`;
      });
      html += `<div class="text-center mt-4"><a class="btn btn-navy" href="faculty-profile.html?dept=${encodeURIComponent(slug)}"><i class="fa-solid fa-table-list"></i>View complete faculty list</a></div>`;
      el.innerHTML = html;
      // fill the HOD name in the page sidebar, if present
      const hod = (groups.hod || [])[0];
      document.querySelectorAll("[data-hod-name]").forEach((n) => (n.textContent = hod ? `${hod.name}, ${hod.designation}` : "To be announced"));
      document.querySelectorAll("[data-faculty-count]").forEach((n) => (n.textContent = list.length));
    }).catch((err) => {
      console.error(err);
      el.innerHTML = `<div class="fac-empty"><i class="fa-solid fa-triangle-exclamation"></i><p>Faculty information could not be loaded. ${location.protocol === "file:" ? "Open the site through a web server (it works once uploaded to hosting)." : "Please try again later."}</p></div>`;
    });
  }

  /* ---------- 2. Faculty profile page ---------- */
  function renderProfile(root) {
    const params = new URLSearchParams(location.search);
    const tbody = root.querySelector("tbody");
    const sel = root.querySelector("#fpDept");
    const search = root.querySelector("#fpSearch");
    const count = root.querySelector("#fpCount");
    const title = document.querySelector("[data-fp-title]");
    const lead = document.querySelector("[data-fp-lead]");
    const back = document.querySelectorAll("[data-fp-back]");
    const crumb = document.querySelector("[data-fp-crumb]");

    getJSON(DATA).then((meta) => {
      const deps = meta.departments || [];
      const levels = meta.levels || {};
      // department selector grouped by level
      const byLevel = {};
      deps.forEach((d) => (byLevel[d.level] = byLevel[d.level] || []).push(d));
      sel.innerHTML = Object.keys(byLevel).map((lv) => `<optgroup label="${esc(levels[lv] || lv)}">${byLevel[lv].map((d) => `<option value="${esc(d.slug)}">${esc(d.name)}</option>`).join("")}</optgroup>`).join("");
      const slug = deps.some((d) => d.slug === params.get("dept")) ? params.get("dept") : deps[0].slug;
      sel.value = slug;
      sel.addEventListener("change", () => { location.href = `faculty-profile.html?dept=${encodeURIComponent(sel.value)}`; });
      const dep = deps.find((d) => d.slug === slug);
      document.title = `Faculty – ${dep.name} | Maha Barathi Engineering College (MBEC)`;
      if (title) title.textContent = dep.name;
      if (lead) lead.textContent = `Faculty profile of the ${dep.level === "PG" ? "programme" : "department"}: AICTE ID, Anna University Faculty Identification Number (AU-FIN), designation and photograph.`;
      if (crumb) crumb.textContent = dep.short;
      back.forEach((a) => { a.href = dep.page; a.querySelector("span") && (a.querySelector("span").textContent = `Back to ${dep.name}`); });

      return getJSON(dep.faculty_file).then((data) => {
        const list = data.faculty || [];
        if (!list.length) {
          tbody.innerHTML = `<tr><td colspan="6" class="text-center py-5 text-muted">Faculty details for this department will be published soon.</td></tr>`;
          count.textContent = "0 faculty"; return;
        }
        tbody.innerHTML = list.map((f) => `
          <tr id="f-${f.sno}" class="${f.role === "HOD" ? "is-hod" : ""}">
            <td data-label="S.No">${esc(f.sno)}</td>
            <td data-label="AICTE No" class="mono">${esc(f.aicte_no) || '<span class="text-muted">—</span>'}</td>
            <td data-label="AU-FIN" class="mono">${esc(f.au_fin) || '<span class="text-muted">—</span>'}</td>
            <td data-label="Name" class="fp-name">${esc(f.name)}${f.role === "HOD" ? ' <span class="fc-badge inline">HOD</span>' : ""}</td>
            <td data-label="Designation">${esc(f.designation)}</td>
            <td data-label="Profile Picture">${photoHTML(f, "fp-photo")}</td>
          </tr>`).join("");
        count.textContent = `${list.length} faculty`;
        // search
        search.addEventListener("input", () => {
          const q = search.value.trim().toLowerCase(); let n = 0;
          tbody.querySelectorAll("tr").forEach((tr) => { const show = !q || tr.textContent.toLowerCase().includes(q); tr.style.display = show ? "" : "none"; n += show; });
          count.textContent = `${n} of ${list.length} faculty`;
        });
        // highlight the clicked faculty member
        if (location.hash) {
          const row = document.getElementById(location.hash.slice(1));
          if (row) { row.classList.add("is-target"); setTimeout(() => row.scrollIntoView({ block: "center", behavior: "smooth" }), 300); }
        }
      });
    }).catch((err) => {
      console.error(err);
      tbody.innerHTML = `<tr><td colspan="6" class="text-center py-5 text-muted">Faculty information could not be loaded. ${location.protocol === "file:" ? "Open the site through a web server (it works once uploaded to hosting)." : "Please try again later."}</td></tr>`;
    });
  }

  document.querySelectorAll("[data-faculty-dept]").forEach(renderDepartment);
  const fp = document.getElementById("facultyProfile");
  if (fp) renderProfile(fp);
})();
