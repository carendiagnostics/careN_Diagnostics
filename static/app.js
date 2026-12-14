(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const TC = window.TC || {};

  /* Opening banner (home page only, once per visit) */
  const sp = $("#splash");
  if (sp) {
    const end = () => { sp.classList.add("hide"); try { sessionStorage.setItem("seen", "1"); } catch (e) {} };
    let seen = false; try { seen = sessionStorage.getItem("seen"); } catch (e) {}
    if (seen) sp.remove(); else setTimeout(end, 3600);
    sp.addEventListener("click", end);
  }

  /* Header shadow, footer year */
  const nav = $(".nav");
  addEventListener("scroll", () => nav.classList.toggle("sc", scrollY > 10), { passive: true });
  $("#yr").textContent = new Date().getFullYear();

  /* Mobile menu */
  const burger = $("#burger"), menu = $("#menu");
  burger.addEventListener("click", () => burger.setAttribute("aria-expanded", menu.classList.toggle("open")));
  $$(".dd > a").forEach(a => a.addEventListener("click", e => {
    if (innerWidth <= 940 && !a.parentElement.classList.contains("open")) { e.preventDefault(); a.parentElement.classList.add("open"); }
  }));
  $$("#menu a").forEach(a => a.addEventListener("click", () => { if (!a.parentElement.classList.contains("dd")) menu.classList.remove("open"); }));

  /* Booking modal */
  const modal = $("#modal");
  const openModal = svc => {
    modal.classList.add("on");
    const sel = $("select[name=service]", modal);
    if (svc) sel.value = svc;
    setTimeout(() => $("input[name=name]", modal).focus(), 250);
  };
  const closeModal = () => modal.classList.remove("on");
  $$("[data-book]").forEach(b => b.addEventListener("click", e => { e.preventDefault(); menu.classList.remove("open"); openModal(b.dataset.book); }));
  $(".x", modal).addEventListener("click", closeModal);
  modal.addEventListener("click", e => { if (e.target === modal) closeModal(); });
  addEventListener("keydown", e => { if (e.key === "Escape") closeModal(); });

  /* Booking forms -> WhatsApp message */
  const today = new Date().toISOString().split("T")[0];
  $$(".bookform").forEach(f => {
    $("input[type=date]", f).min = today;
    f.addEventListener("submit", e => {
      e.preventDefault();
      const v = Object.fromEntries(new FormData(f));
      const home = !!v.home;
      const msg = [
        `Hello ${TC.name}, I would like to book an appointment.`,
        `Test/Package: ${v.service}`,
        `Date: ${v.date}`, `Time: ${v.time}`,
        `Name: ${v.name}`, `Phone: ${v.phone}`,
        v.addr ? `Location: ${v.addr}` : "",
        home ? `Home sample collection: Yes (+₹${TC.home_fee})` : "Home sample collection: No (lab visit)"
      ].filter(Boolean).join("\n");
      window.open(`https://wa.me/${TC.wa}?text=${encodeURIComponent(msg)}`, "_blank", "noopener");
      closeModal();
    });
  });

  /* Tests scroller: all tests by default, optional category filter, arrow buttons */
  const fbar = $("#fbar"), box = $("#cards"), cards = $$("#cards .tcard");
  const prev = $(".sbtn.prev"), next = $(".sbtn.next");
  let cat = "";
  const edges = () => {
    prev.disabled = box.scrollLeft < 4;
    next.disabled = box.scrollLeft + box.clientWidth >= box.scrollWidth - 4;
  };
  const apply = () => {
    cards.forEach(c => { c.style.display = !cat || c.dataset.c.split(" ").includes(cat) ? "" : "none"; });
    box.scrollTo({ left: 0, behavior: "auto" }); edges();
  };
  const step = () => (cards.find(c => c.offsetParent) || { offsetWidth: 320 }).offsetWidth + 20;
  prev.addEventListener("click", () => box.scrollBy({ left: -step(), behavior: "smooth" }));
  next.addEventListener("click", () => box.scrollBy({ left: step(), behavior: "smooth" }));
  box.addEventListener("scroll", edges, { passive: true });
  addEventListener("resize", edges);
  $$("[data-cat]").forEach(el => el.addEventListener("click", e => {
    e.preventDefault(); cat = el.dataset.cat;
    $("#fname").textContent = el.dataset.label; fbar.hidden = false;
    menu.classList.remove("open"); apply();
    $("#popular").scrollIntoView({ behavior: "smooth" });
  }));
  $("#fclear").addEventListener("click", () => { cat = ""; fbar.hidden = true; apply(); });
  edges();

  /* Scroll reveal + counters */
  const count = el => {
    const to = +el.dataset.to, suf = el.dataset.suf || "", t0 = performance.now();
    const step = t => { const p = Math.min((t - t0) / 1200, 1); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))) + (p === 1 ? suf : ""); if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      en.target.classList.add("in");
      if (en.target.classList.contains("num")) count(en.target);
      io.unobserve(en.target);
    }), { threshold: .15 });
    $$(".rv, .num").forEach(el => io.observe(el));
  } else {
    $$(".rv").forEach(el => el.classList.add("in")); $$(".num").forEach(el => el.textContent = el.dataset.to + (el.dataset.suf || ""));
  }
})();
