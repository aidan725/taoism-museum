// Motion for the exhibit. See DESIGN.md section 7.
// Change MOTION_TIER to "L1" to keep only soft fade-ins and hover states.
const MOTION_TIER = "L2";

(function () {
  const root = document.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const canHover = matchMedia("(hover: hover)").matches;
  const L2 = MOTION_TIER === "L2" && !reduce;
  root.classList.add("js", L2 ? "motion-l2" : "motion-l1");

  const css = name => getComputedStyle(root).getPropertyValue(name).trim();

  // ---------- Mobile nav ----------
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open);
    });
  }

  // ---------- Split headings into words (Hero H1 + Section H2) ----------
  function split(el) {
    if (el.dataset.split) return;
    el.dataset.split = "1";
    const walk = node => {
      Array.from(node.childNodes).forEach(child => {
        if (child.nodeType === 3) {
          const frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(part => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            const s = document.createElement("span");
            s.className = "split-word";
            s.textContent = part;
            frag.appendChild(s);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1 && !child.classList.contains("split-word")) {
          if (child.classList.contains("accent-word")) {
            child.classList.add("split-word");
          } else {
            walk(child);
          }
        }
      });
    };
    walk(el);
    el.querySelectorAll(".split-word").forEach((w, i) => {
      w.style.transitionDelay = `${Math.min(i * (el.tagName === "H1" ? 0.12 : 0.06), 0.8)}s`;
    });
  }

  if (L2) {
    document.querySelectorAll(".cover h1, .prose h2, .galleries-head h2").forEach(split);
  }

  // ---------- Scroll reveal (L1 + L2) ----------
  const revealTargets = [
    ".prose > *:not(.map-wrap)", ".page-head > div", ".intro > *", ".galleries-head",
    ".bento > .tile", ".also", ".endnote", ".cover-inner > *",
  ];
  const els = document.querySelectorAll(revealTargets.join(","));
  els.forEach(el => el.classList.add("reveal"));
  document.querySelectorAll(".prose h2, .galleries-head h2").forEach(h => h.classList.add("reveal"));

  // Stagger tiles in the bento grid
  document.querySelectorAll(".bento > .tile").forEach((t, i) => {
    t.style.transitionDelay = `${Math.min(i * 0.08, 0.4)}s`;
  });

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add("in-view");
      io.unobserve(e.target);
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  document.querySelectorAll(".reveal, .cover h1").forEach(el => io.observe(el));

  // ---------- Nav state + reading progress ----------
  const mast = document.querySelector(".masthead");
  const bar = document.querySelector(".progress");
  const parallax = L2 ? document.querySelector(".cover-img") : null;
  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const y = window.scrollY;
      if (mast) mast.classList.toggle("scrolled", y > 60);
      if (bar && L2) {
        const max = document.documentElement.scrollHeight - window.innerHeight;
        bar.style.transform = `scaleX(${max > 0 ? Math.min(y / max, 1) : 0})`;
      }
      if (parallax && y < window.innerHeight * 1.2) {
        parallax.style.transform = `translateY(${y * 0.25}px)`;
      }
      ticking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (!L2) return;

  // ---------- Magnet on the main call to action (hover devices only) ----------
  if (canHover) {
    document.querySelectorAll("[data-magnet]").forEach(btn => {
      let raf = null;
      btn.addEventListener("pointermove", e => {
        if (raf) return;
        raf = requestAnimationFrame(() => {
          const r = btn.getBoundingClientRect();
          const dx = ((e.clientX - r.left) / r.width - 0.5) * 12;
          const dy = ((e.clientY - r.top) / r.height - 0.5) * 10;
          btn.style.transform = `translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px)`;
          raf = null;
        });
      });
      btn.addEventListener("pointerleave", () => { btn.style.transform = ""; });
    });
  }

  // ---------- Word band: pause when off-screen ----------
  const band = document.querySelector(".band");
  if (band) {
    new IntersectionObserver(([e]) => band.classList.toggle("paused", !e.isIntersecting)).observe(band);
  }

  // ---------- Ink threads behind the landing title ----------
  const canvas = document.querySelector(".threads");
  if (canvas && window.innerWidth >= 640) {
    const ctx = canvas.getContext("2d");
    const ink = css("--bg-rgb");
    const accent = css("--accent-rgb");
    let w, h, dpr, visible = true, t = 0;
    const lines = Array.from({ length: 7 }, (_, i) => ({
      y: 0.35 + i * 0.07,
      amp: 18 + i * 6,
      freq: 0.0016 + i * 0.00025,
      speed: 0.00018 + i * 0.00004,
      phase: i * 1.7,
      color: i === 3 ? accent : ink,
      alpha: i === 3 ? 0.35 : 0.12,
    }));
    function size() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = canvas.clientWidth; h = canvas.clientHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function draw(now) {
      if (!visible) return;
      t = now;
      ctx.clearRect(0, 0, w, h);
      lines.forEach(l => {
        ctx.beginPath();
        for (let x = 0; x <= w; x += 8) {
          const y = l.y * h + Math.sin(x * l.freq + t * l.speed + l.phase) * l.amp
                  + Math.sin(x * l.freq * 2.3 - t * l.speed * 0.7) * l.amp * 0.35;
          x === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
        }
        ctx.strokeStyle = `rgba(${l.color}, ${l.alpha})`;
        ctx.lineWidth = 1.2;
        ctx.stroke();
      });
      requestAnimationFrame(draw);
    }
    size();
    window.addEventListener("resize", size);
    new IntersectionObserver(([e]) => {
      const was = visible;
      visible = e.isIntersecting;
      if (visible && !was) requestAnimationFrame(draw);
    }).observe(canvas);
    requestAnimationFrame(draw);
  }
})();
