import { profile } from "./data.js";

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

function renderProfile() {
  $("#hero-name").textContent = profile.name;
  $("#hero-title").textContent = profile.title;
  $("#hero-tagline").textContent = profile.tagline;
  $("#about-text").textContent = profile.about;
  $("#footer-copy").textContent = `© ${new Date().getFullYear()} ${profile.name}`;
  $("#contact-email").textContent = profile.email;
  $("#contact-email").href = `mailto:${profile.email}`;
  $("#contact-location").textContent = profile.location;

  const gh = $("#link-github");
  const li = $("#link-linkedin");
  gh.href = profile.links.github;
  li.href = profile.links.linkedin;

  const skillsEl = $("#skills-grid");
  skillsEl.innerHTML = profile.skills
    .map(
      (s) => `
      <article class="group rounded-2xl border border-slate-800/80 bg-slate-900/40 p-5 transition hover:border-cyan-500/40 hover:bg-slate-900/70">
        <h3 class="font-semibold text-slate-100">${escapeHtml(s.name)}</h3>
        <p class="mt-2 text-sm leading-relaxed text-slate-400">${escapeHtml(s.detail)}</p>
      </article>`
    )
    .join("");

  const projectsEl = $("#projects-list");
  projectsEl.innerHTML = profile.projects
    .map(
      (p) => `
      <article class="flex flex-col rounded-2xl border border-slate-800/80 bg-gradient-to-b from-slate-900/60 to-slate-950/40 p-6 shadow-lg shadow-black/20 transition hover:border-cyan-500/30">
        <h3 class="text-lg font-semibold text-slate-100">${escapeHtml(p.title)}</h3>
        <p class="mt-2 flex-1 text-sm leading-relaxed text-slate-400">${escapeHtml(p.description)}</p>
        <ul class="mt-4 flex flex-wrap gap-2" aria-label="Tecnologias">
          ${p.stack.map((t) => `<li class="rounded-md bg-slate-800/80 px-2 py-0.5 text-xs text-cyan-300/90">${escapeHtml(t)}</li>`).join("")}
        </ul>
        <div class="mt-5 flex gap-3 text-sm">
          <a class="font-medium text-cyan-400 underline-offset-4 hover:underline" href="${escapeAttr(p.href)}">Ver projeto</a>
          <a class="text-slate-500 underline-offset-4 hover:text-slate-300 hover:underline" href="${escapeAttr(p.repo)}">Código</a>
        </div>
      </article>`
    )
    .join("");
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

function escapeAttr(str) {
  return String(str).replace(/"/g, "&quot;");
}

function setupNav() {
  const btn = $("#menu-toggle");
  const panel = $("#mobile-menu");
  const links = $$("#mobile-menu a");

  btn.addEventListener("click", () => {
    const open = panel.classList.toggle("hidden") === false;
    btn.setAttribute("aria-expanded", String(open));
  });

  links.forEach((a) =>
    a.addEventListener("click", () => {
      panel.classList.add("hidden");
      btn.setAttribute("aria-expanded", "false");
    })
  );

  const sections = $$("section[id]");
  const navLinks = $$('a[data-section]');

  const obs = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        const id = e.target.id;
        navLinks.forEach((link) => {
          const match = link.getAttribute("data-section") === id;
          link.classList.toggle("text-cyan-400", match);
          link.classList.toggle("text-slate-300", !match);
        });
      });
    },
    { rootMargin: "-40% 0px -50% 0px", threshold: 0 }
  );

  sections.forEach((s) => obs.observe(s));
}

document.documentElement.classList.add("scroll-smooth");
renderProfile();
setupNav();
