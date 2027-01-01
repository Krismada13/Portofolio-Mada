(() => {
  const S = window.SITE || {}, root = document.body.dataset.root || "";
  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // mobile menu
  const menu = $(".menu"), links = $(".links");
  const toggle = open => { links.classList.toggle("open", open); menu.setAttribute("aria-expanded", open); };
  menu.onclick = () => toggle(!links.classList.contains("open"));
  links.onclick = e => { if (e.target.closest("a")) toggle(false); };
  document.addEventListener("keydown", e => { if (e.key === "Escape") toggle(false); });

  // details from config.js
  const channel = {
    email: v => ["mailto:" + v, v],
    whatsapp: v => ["https://wa.me/" + v.replace(/\D/g, ""), "+" + v.replace(/\D/g, "")],
    instagram: v => [v, "@" + v.replace(/\/+$/, "").split("/").pop()],
    linkedin: v => [v, "View profile"]
  };
  $$("[data-contact]").forEach(a => {
    const key = a.dataset.contact, v = S[key];
    if (!v) return a.remove();
    const [href, label] = channel[key](v);
    a.href = href; $("span", a).textContent = label;
    if (key !== "email") { a.target = "_blank"; a.rel = "noopener"; }
  });
  $$("[data-cv]").forEach(a => S.cv ? a.href = root + S.cv : a.remove());
  if (S.portrait) $$("[data-portrait]").forEach(el => {
    el.append(Object.assign(new Image(), { src: root + S.portrait, alt: "Portrait of Antonius Krismada Wahyuanta" }));
    el.hidden = false;
  });

  // figures count up from 0 the first time they are seen
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const count = new IntersectionObserver(es => es.forEach(({ isIntersecting, target: el }) => {
      if (!isIntersecting) return;
      count.unobserve(el);
      const final = el.dataset.count, end = +final.replace(/\D/g, ""), suffix = final.endsWith("+") ? "+" : "", t0 = performance.now();
      const tick = t => {
        const p = Math.min(Math.max(t - t0, 0) / 1600, 1);
        el.textContent = p < 1 ? Math.round(end * (1 - (1 - p) ** 4)).toLocaleString("en-US") + suffix : final;
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }), { threshold: .6 });
    $$("[data-count]").forEach(el => count.observe(el));
  }

  // project filter
  const works = $(".works"), buttons = $$(".filters button");
  buttons.forEach(b => b.onclick = () => {
    buttons.forEach(x => x.setAttribute("aria-pressed", x === b));
    const all = b.dataset.f === "All";
    works.classList.toggle("filtered", !all);
    $$(".work").forEach(w => w.hidden = !all && w.dataset.cat !== b.dataset.f);
  });

  // highlight the current section in the nav
  const spy = new IntersectionObserver(es => es.forEach(e => e.isIntersecting &&
    $$(".links a").forEach(a => a.classList.toggle("on", a.hash === "#" + e.target.id))), { rootMargin: "-40% 0px -55%" });
  if (!root) $$("section[id]").forEach(s => spy.observe(s));

  // moving covers: pause button
  const pause = $(".pause");
  if (pause) pause.onclick = () => {
    const stopped = $(".wall").classList.toggle("stopped");
    pause.setAttribute("aria-pressed", stopped);
  };

  // case-study image viewer: arrows, keyboard, swipe
  const box = $(".viewer");
  if (box) {
    const shots = $$(".shot"), zoom = new Image();
    let at = 0, startX = null;
    const show = i => {
      at = (i + shots.length) % shots.length;
      if (!zoom.isConnected) $("#next").before(zoom);
      const src = $("img", shots[at]);
      zoom.src = src.src; zoom.alt = src.alt;
      $("#cap").textContent = shots[at].dataset.cap;
      $("#pos").textContent = `${at + 1} of ${shots.length}`;
    };
    shots.forEach((b, i) => b.onclick = () => { show(i); box.showModal(); });
    $("#prev").onclick = () => show(at - 1);
    $("#next").onclick = () => show(at + 1);
    $("#close").onclick = () => box.close();
    box.onclick = e => { if (e.target === box || e.target.classList.contains("stage")) box.close(); };
    box.onkeydown = e => { if (e.key === "ArrowLeft") show(at - 1); if (e.key === "ArrowRight") show(at + 1); };
    zoom.onpointerdown = e => { startX = e.clientX; };
    box.onpointerup = e => {
      if (startX !== null && Math.abs(e.clientX - startX) > 50) show(at + (e.clientX < startX ? 1 : -1));
      startX = null;
    };
    box.addEventListener("close", () => shots[at].focus({ preventScroll: true }));
  }
})();
