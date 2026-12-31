(() => {
  const S = window.SITE || {}, root = document.body.dataset.root || "";
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const motion = !matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.documentElement.classList.add("js");

  const menu = $(".menu"), links = $(".links");
  menu.onclick = () => menu.setAttribute("aria-expanded", links.classList.toggle("open"));
  links.onclick = () => { links.classList.remove("open"); menu.setAttribute("aria-expanded", "false"); };

  // portrait and project images from config.js
  const img = (src, alt) => Object.assign(new Image(), { src: root + src, alt, loading: "lazy", decoding: "async" });
  if (S.portrait) $$("[data-portrait]").forEach(el => {
    const i = img(S.portrait, "Portrait of Antonius Krismada Wahyuanta");
    i.onload = () => { const a = $(".mono", el) || $("span", el); a && a.remove(); };
    el.insertBefore(i, $(".ctas", el));
  });
  $$("[data-art]").forEach(el => {
    const list = (S.images || {})[el.dataset.art], src = list && list[+el.dataset.i || 0];
    if (src) el.replaceChildren(img(src, el.dataset.alt || ""));
  });

  // contact channels
  const href = { email: v => "mailto:" + v, linkedin: v => v, instagram: v => v, whatsapp: v => "https://wa.me/" + v.replace(/\D/g, "") };
  $$("[data-contact]").forEach(el => {
    const k = el.dataset.contact, v = S[k]; if (!v) return;
    const a = document.createElement("a"); a.className = "channel"; a.href = href[k](v);
    if (k !== "email") { a.target = "_blank"; a.rel = "noopener"; }
    a.innerHTML = el.innerHTML; $("span", a).textContent = v; el.replaceWith(a);
  });
  const cv = $("#cv");
  if (cv) cv.onclick = () => {
    if (!S.cv) { $("#cvnote").textContent = "Add your CV file path in assets/config.js to turn this on."; return; }
    const a = document.createElement("a"); a.href = root + S.cv; a.download = ""; a.click();
  };

  // portfolio filter
  $$(".filters button").forEach(b => b.onclick = () => {
    $$(".filters button").forEach(x => x.setAttribute("aria-pressed", x === b));
    $$(".work").forEach(w => w.hidden = b.dataset.f !== "All" && !w.dataset.cat.split("|").includes(b.dataset.f));
  });

  // process steps
  const steps = $$(".step"), open = s => steps.forEach(x => x.setAttribute("aria-expanded", x === s));
  steps.forEach(s => { s.onclick = s.onfocus = s.onmouseenter = () => open(s); });

  // counters and nav highlight
  if ("IntersectionObserver" in window) {
    const count = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; count.unobserve(e.target);
      const el = e.target, end = +el.dataset.count, t0 = performance.now();
      const tick = t => { const p = Math.min((t - t0) / 1400, 1);
        el.textContent = Math.round(end * (1 - (1 - p) ** 3)).toLocaleString("en-US") + (el.dataset.suffix || "");
        if (p < 1) requestAnimationFrame(tick); };
      if (motion) requestAnimationFrame(tick);
    }), { threshold: .6 });
    $$("[data-count]").forEach(e => count.observe(e));
    const spy = new IntersectionObserver(es => es.forEach(e => e.isIntersecting &&
      $$(".links a").forEach(a => a.classList.toggle("on", a.hash === "#" + e.target.id))), { rootMargin: "-40% 0px -55%" });
    $$("section[id]").forEach(s => spy.observe(s));
  }

  // case-study gallery
  const g = $(".gallery");
  if (g) {
    const by = d => g.scrollBy({ left: d * g.firstElementChild.offsetWidth, behavior: motion ? "smooth" : "auto" });
    $("#prev").onclick = () => by(-1); $("#next").onclick = () => by(1);
    g.onkeydown = e => { if (e.key === "ArrowRight") by(1); if (e.key === "ArrowLeft") by(-1); };
    const d = $("dialog");
    $$("button", g).forEach(b => b.onclick = () => { $("#zoom").replaceChildren(...[...b.children].map(c => c.cloneNode(true))); d.showModal(); });
    $("#close").onclick = () => d.close();
  }
})();
