(function () {
  const P = window.PAPER;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const paras = (t) => esc(t).split(/\n\n+/).map((p) => `<p>${p}</p>`).join("");

  document.title = P.name + " – पहिले पान";
  $("paper-name").textContent = P.name;
  $("tagline").textContent = P.tagline;
  $("edition").textContent = P.edition;
  $("price").textContent = P.price;
  const d = P.date ? new Date(P.date) : new Date();
  $("date").textContent = d.toLocaleDateString("mr-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric" });

  const photo = (a) => a.photo
    ? `<figure><img src="${esc(a.photo)}" alt="${esc(a.caption || a.title)}" onerror="this.closest('figure').remove()">` +
      (a.caption ? `<figcaption>${esc(a.caption)}</figcaption>` : "") + `</figure>`
    : "";

  const story = (a, cls = "") => `
    <div class="story ${cls}">
      ${a.kicker ? `<div class="kicker">${esc(a.kicker)}</div>` : ""}
      <h2>${esc(a.title)}</h2>
      ${a.byline ? `<div class="byline">${esc(a.byline)}</div>` : ""}
      ${photo(a)}
      <div class="body">${paras(a.body)}</div>
    </div>`;

  const by = (slot) => P.articles.filter((a) => a.slot === slot);

  const lead = by("lead")[0];
  if (lead) $("lead").innerHTML = story(lead, "lead-story");
  $("side").innerHTML = by("side").map((a) => story(a, "side-story")).join("");
  $("main").innerHTML = by("main").map((a) => story(a)).join("");
  $("briefs").innerHTML = by("brief").map((a) =>
    `<div class="brief"><strong>${esc(a.title)}</strong> ${esc(a.body)}</div>`).join("");
})();
