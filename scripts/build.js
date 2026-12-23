#!/usr/bin/env node
/* Build statique de PPR-Solution.
   - src/pages/*.html  : pages (frontmatter YAML + contenu du <main>)
   - content/blog/*.md : articles (contrat décrit dans BLOG_AUTHORING.md)
   Sorties à la racine : *.html, blog.html, blog/<slug>/index.html, sitemap.xml.
   Le build est déterministe et n'effectue aucun appel réseau. */
const fs = require("node:fs");
const path = require("node:path");
const YAML = require("yaml");
const { loadPosts, checkTarget } = require("./blog-markdown");
const { SITE, escapeHtml, absoluteUrl, renderPage } = require("./layout");

const ROOT = path.join(__dirname, "..");
const WORDS_PER_MINUTE = 220;
// Séries d'articles, dans l'ordre de publication (pas dans l'ordre du plan éditorial) :
// l'encart « Dans cette série » propose seulement l'article précédent et le suivant, sans numéro.
const SERIES = [
  {
    title: "Facturation électronique",
    slugs: [
      "facturation-electronique-tpe-2026-2027",
      "factur-x-ubl-cii-formats-facture-electronique",
      "facture-electronique-rejetee",
      "logiciel-facturation-format-incompatible",
      "norme-en-16931-facture-electronique",
    ],
  },
];

// Trois types d'articles, reconnaissables sur les cartes, dans le filtre du blog et en tête d'article.
const KINDS = {
  "Formation": { key: "formation", plural: "Formations", hint: "Comprendre comment fonctionne un site, schémas à l'appui." },
  "Guide pratique": { key: "guide", plural: "Guides pratiques", hint: "Résoudre un problème précis, étape par étape." },
  "Actualité": { key: "news", plural: "Actualités", hint: "Un événement daté : faille, réforme, changement d'un prestataire." },
};
const kindOf = (post) => KINDS[post.category];

// Parcours de formation : étapes dans l'ordre pédagogique (numérotées, contrairement aux séries).
// Une étape sans slug publié est affichée « à venir ».
const PARCOURS = [
  {
    title: "Comprendre l'infrastructure d'un site",
    steps: [
      { title: "Ce qui se passe quand on visite un site web" },
      { slug: "domaine-hebergement-difference", title: "Domaine, DNS, hébergement : qui fait quoi" },
      { title: "Reverse proxy et load balancer" },
      { title: "Sauvegarde, snapshot et réplication" },
      { title: "Le RAID : plusieurs disques pour n'en perdre aucun" },
      { title: "Les VLAN : séparer les réseaux sans tirer de câbles" },
    ],
  },
];

const PAGE_FIELDS = new Set(["title", "description", "output", "nav", "robots", "scripts", "sitemap", "prefix", "schema"]);

function formatDateFr(date) {
  return new Intl.DateTimeFormat("fr-FR", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${date}T00:00:00Z`));
}

function decodeEntities(value) {
  return String(value).replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'");
}

function countWords(html) {
  const text = decodeEntities(String(html).replace(/<[^>]+>/g, " "));
  return (text.match(/[\p{L}\p{N}]+(?:[’'-][\p{L}\p{N}]+)*/gu) || []).length;
}

function preparePost(post) {
  const minutes = Math.max(1, Math.ceil(countWords(post.content_html) / WORDS_PER_MINUTE));
  return { ...post, reading_minutes: minutes, reading_time: `${minutes} min de lecture` };
}

function headingSlug(label) {
  return decodeEntities(label.replace(/<[^>]*>/g, " ")).normalize("NFD").replace(/[̀-ͯ]/g, "")
    .toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "section";
}

function addHeadingIds(html) {
  const used = new Set();
  const headings = [];
  const content = html.replace(/<h([2-4])>([\s\S]*?)<\/h\1>/g, (match, level, label) => {
    const base = headingSlug(label);
    let id = base;
    for (let n = 2; used.has(id); n++) id = `${base}-${n}`;
    used.add(id);
    if (level === "2") headings.push({ id, label: decodeEntities(label.replace(/<[^>]*>/g, "")) });
    return `<h${level} id="${id}">${label}</h${level}>`;
  });
  return { content, headings };
}

/* ---------- Composants de blog ---------- */

function kindBadge(post) {
  return `<span class="post-kind post-kind-${kindOf(post).key}">${escapeHtml(post.category)}</span>`;
}

function postCard(post, prefix = "") {
  return `<li class="post-card post-card-${kindOf(post).key}" data-kind="${kindOf(post).key}">
          <p class="post-meta">${kindBadge(post)}<time datetime="${post.date}">${formatDateFr(post.date)}</time></p>
          <h3><a href="${prefix}blog/${post.slug}/">${escapeHtml(post.title)}</a></h3>
          <p>${escapeHtml(post.description)}</p>
          <p class="post-reading">${escapeHtml(post.reading_time)}</p>
        </li>`;
}

function latestPosts(posts, prefix = "", count = 3) {
  return `<ul class="post-list">
        ${posts.slice(0, count).map((post) => postCard(post, prefix)).join("\n        ")}
      </ul>`;
}

function parcoursSteps(parcours, posts) {
  const bySlug = new Map(posts.map((post) => [post.slug, post]));
  return parcours.steps.map((step, index) => {
    if (step.slug && !bySlug.has(step.slug)) throw new Error(`Parcours « ${parcours.title} » : article introuvable (${step.slug})`);
    return { ...step, number: index + 1, post: step.slug ? bySlug.get(step.slug) : null };
  });
}

function renderParcoursBlock(parcours, posts) {
  const steps = parcoursSteps(parcours, posts);
  const published = steps.filter((step) => step.post).length;
  return `<section class="parcours" aria-labelledby="parcours-title" data-kind-block="formation">
          <div class="parcours-head">
            <p class="tag-eyebrow" aria-hidden="true">parcours</p>
            <h2 id="parcours-title">${escapeHtml(parcours.title)}</h2>
            <p>${steps.length} étapes, dans l'ordre, pour comprendre ce qui se passe entre le navigateur d'un visiteur et les serveurs qui font tourner votre site. ${published} sur ${steps.length} disponible${published > 1 ? "s" : ""}.</p>
          </div>
          <ol class="parcours-steps">
            ${steps.map((step) => `<li class="parcours-step${step.post ? "" : " is-planned"}">
              <span class="parcours-num" aria-hidden="true">${step.number}</span>
              ${step.post ? `<a href="blog/${step.post.slug}/">${escapeHtml(step.title)}</a><span class="parcours-status">${escapeHtml(step.post.reading_time)}</span>` : `<span class="parcours-title">${escapeHtml(step.title)}</span><span class="parcours-status">à venir</span>`}
            </li>`).join("\n            ")}
          </ol>
        </section>`;
}

function renderBlogIndex(posts) {
  const counts = Object.fromEntries(Object.keys(KINDS).map((name) => [name, posts.filter((post) => post.category === name).length]));
  const filter = `<div class="blog-filter" data-blog-filter hidden>
          <p class="blog-filter-label" id="blog-filter-label">Que cherchez-vous&nbsp;?</p>
          <ul class="blog-filter-choices" aria-labelledby="blog-filter-label">
            <li><button type="button" class="blog-filter-btn" data-filter="all" aria-pressed="true"><span class="blog-filter-name">Tout <span class="blog-filter-count">${posts.length}</span></span><span class="blog-filter-hint">Tous les articles, du plus récent au plus ancien.</span></button></li>
            ${Object.entries(KINDS).map(([name, kind]) => `<li><button type="button" class="blog-filter-btn blog-filter-btn-${kind.key}" data-filter="${kind.key}" aria-pressed="false"><span class="blog-filter-name"><span class="post-kind post-kind-${kind.key}">${escapeHtml(name)}</span> <span class="blog-filter-count">${counts[name]}</span></span><span class="blog-filter-hint">${escapeHtml(kind.hint)}</span></button></li>`).join("\n            ")}
          </ul>
          <p class="sr-only" aria-live="polite" data-blog-filter-status></p>
        </div>`;
  const body = `    <section class="section page-intro" aria-labelledby="blog-title">
      <div class="container">
        <p class="tag-eyebrow" aria-hidden="true">blog</p>
        <h1 id="blog-title">Comprendre ce qui se passe sur votre site</h1>
        <p class="lead">Des formations pour comprendre comment fonctionne un site, des guides pratiques pour résoudre un problème précis, et l'actualité vérifiée de PHP, de l'hébergement et de la sécurité. Chaque article cite ses sources officielles.</p>
        ${filter}
      </div>
    </section>
    <section class="section section-tight" aria-label="Articles">
      <div class="container">
        ${PARCOURS.map((parcours) => renderParcoursBlock(parcours, posts)).join("\n")}
        <ul class="post-list post-list-full" data-blog-list>
        ${posts.map((post) => postCard(post)).join("\n        ")}
        </ul>
      </div>
    </section>`;
  const schema = {
    "@context": "https://schema.org", "@type": "Blog", name: "Blog PPR-Solution", url: absoluteUrl("blog.html"), inLanguage: "fr-FR",
    blogPost: posts.map((post) => ({ "@type": "BlogPosting", headline: post.title, url: absoluteUrl(`blog/${post.slug}/index.html`), datePublished: post.date }))
  };
  return renderPage({
    meta: { title: "Blog · Formations, guides pratiques et actualités web · PPR-Solution", description: "Formations pour comprendre comment fonctionne un site, guides pratiques pour résoudre un problème précis et actualités vérifiées sur PHP, l'hébergement et la sécurité.", output: "blog.html", nav: "blog", schema },
    body
  });
}

// Article précédent et suivant dans la série du post, d'après l'ordre de publication.
function seriesNeighbours(post, posts) {
  const series = SERIES.find((item) => item.slugs.includes(post.slug));
  if (!series) return null;
  const bySlug = new Map(posts.map((other) => [other.slug, other]));
  for (const slug of series.slugs) {
    if (!bySlug.has(slug)) throw new Error(`Série « ${series.title} » : article introuvable (${slug})`);
  }
  const index = series.slugs.indexOf(post.slug);
  return {
    title: series.title,
    previous: index > 0 ? bySlug.get(series.slugs[index - 1]) : null,
    next: index < series.slugs.length - 1 ? bySlug.get(series.slugs[index + 1]) : null,
  };
}

function renderSeries(series, prefix) {
  if (!series || (!series.previous && !series.next)) return "";
  const link = (other, label, kind) =>
    `<li class="article-series-${kind}"><span class="article-series-dir">${label}</span><a href="${prefix}blog/${other.slug}/">${escapeHtml(other.title)}</a></li>`;
  return `<nav class="article-series" aria-labelledby="series-title">
            <p id="series-title" class="article-series-title">Dans cette série&nbsp;: ${escapeHtml(series.title)}</p>
            <ul>${series.previous ? link(series.previous, "Article précédent", "prev") : ""}${series.next ? link(series.next, "Article suivant", "next") : ""}</ul>
          </nav>`;
}

// « À lire aussi » : d'abord les articles de la même prestation ou qui partagent une étiquette,
// puis ceux de la même catégorie ; à score égal, l'ordre du blog (le plus récent d'abord).
function relatedScore(post, other) {
  let score = 0;
  const hasService = (item) => item.service_url !== "prestations.html";
  if (hasService(post) && other.service_url === post.service_url) score += 3;
  // Même famille : un article d'assistance (lié à une prestation) appelle un autre article d'assistance.
  if (hasService(post) === hasService(other)) score += 2;
  score += other.tags.filter((tag) => post.tags.includes(tag)).length * 2;
  if (other.category === post.category) score += 1;
  return score;
}

function relatedPosts(post, others, exclude = new Set()) {
  return others
    .filter((other) => other.slug !== post.slug && !exclude.has(other.slug))
    .map((other, index) => ({ other, index, score: relatedScore(post, other) }))
    .sort((a, b) => b.score - a.score || a.index - b.index)
    .slice(0, 2)
    .map(({ other }) => other);
}

function parcoursContext(post, posts) {
  const parcours = PARCOURS.find((item) => item.steps.some((step) => step.slug === post.slug));
  if (!parcours) return null;
  const steps = parcoursSteps(parcours, [post, ...posts]);
  const index = steps.findIndex((step) => step.slug === post.slug);
  return { title: parcours.title, steps, current: steps[index], next: steps.slice(index + 1).find((step) => step.post) || steps[index + 1] || null };
}

function renderParcoursStrip(ctx, prefix) {
  if (!ctx) return "";
  return `<nav class="parcours-strip" aria-label="Parcours de formation">
            <p class="parcours-strip-title"><a href="${prefix}blog.html?type=formation">Parcours&nbsp;: ${escapeHtml(ctx.title)}</a> <span>Étape ${ctx.current.number} sur ${ctx.steps.length}</span></p>
            <ol class="parcours-dots">${ctx.steps.map((step) => {
              const state = step === ctx.current ? " is-current" : step.post ? " is-published" : " is-planned";
              const label = `${step.number}. ${escapeHtml(step.title)}${step.post ? "" : " (à venir)"}`;
              const inner = step.post && step !== ctx.current ? `<a href="${prefix}blog/${step.post.slug}/" title="${label}"><span class="sr-only">${label}</span></a>` : `<span title="${label}"${step === ctx.current ? ' aria-current="step"' : ""}><span class="sr-only">${label}</span></span>`;
              return `<li class="parcours-dot${state}">${inner}</li>`;
            }).join("")}</ol>
          </nav>`;
}

function renderParcoursNext(ctx, prefix) {
  if (!ctx || !ctx.next) return "";
  const next = ctx.next;
  return `<nav class="parcours-next" aria-labelledby="parcours-next-title">
            <p id="parcours-next-title" class="parcours-next-label">Étape suivante du parcours · ${next.number} sur ${ctx.steps.length}</p>
            ${next.post ? `<a href="${prefix}blog/${next.post.slug}/">${escapeHtml(next.title)}</a>` : `<p class="parcours-next-planned">${escapeHtml(next.title)} <span>à venir</span></p>`}
            <a class="link" href="${prefix}blog.html?type=formation">Voir tout le parcours</a>
          </nav>`;
}

function renderNewsNote(post) {
  if (kindOf(post).key !== "news") return "";
  const ref = post.updated || post.date;
  return `<p class="news-note"><strong>Article d'actualité.</strong> Il décrit la situation au <time datetime="${ref}">${formatDateFr(ref)}</time>. Les choses ont pu évoluer depuis : fiez-vous aux sources citées pour l'état actuel.</p>`;
}

function renderAuthor(post, prefix) {
  if (!post.author) return "";
  return ` · <span>${escapeHtml(post.author.role)}&nbsp;: <a href="${prefix}a-propos.html">${escapeHtml(post.author.name)}</a></span>`;
}

function renderArticle(post, others) {
  const prefix = "../../";
  const output = `blog/${post.slug}/index.html`;
  const { content, headings } = addHeadingIds(post.content_html);
  const toc = headings.length >= 3
    ? `<nav class="article-toc" aria-labelledby="toc-title"><p id="toc-title" class="article-toc-title">Dans cet article</p><ol>${headings.map((h) => `<li><a href="#${h.id}">${escapeHtml(h.label)}</a></li>`).join("")}</ol></nav>`
    : "";
  const series = seriesNeighbours(post, others);
  const parcours = parcoursContext(post, others);
  // « À lire aussi » ne répète pas les articles déjà proposés par l'encart de série.
  const inSeries = new Set([series?.previous?.slug, series?.next?.slug].filter(Boolean));
  const related = relatedPosts(post, others, inSeries);
  const updated = post.updated && post.updated !== post.date
    ? ` · <span>Mis à jour le <time datetime="${post.updated}">${formatDateFr(post.updated)}</time></span>` : "";
  const organisation = { "@id": `${SITE.baseUrl}/#organisation`, "@type": "Organization", name: SITE.name, url: absoluteUrl("index.html") };
  const person = post.author ? { "@type": "Person", name: post.author.name, url: absoluteUrl("a-propos.html"), worksFor: { "@id": `${SITE.baseUrl}/#organisation` } } : null;
  const schema = {
    "@context": "https://schema.org",
    "@graph": [
      { "@type": "BlogPosting", headline: post.title, description: post.meta_description, datePublished: post.date, dateModified: post.updated || post.date, inLanguage: "fr-FR", mainEntityOfPage: absoluteUrl(output), author: post.author?.role === "Rédaction" ? person : organisation, ...(post.author?.role === "Relecture technique" ? { contributor: person } : {}), publisher: { "@id": `${SITE.baseUrl}/#organisation`, "@type": "Organization", name: SITE.name } },
      { "@type": "BreadcrumbList", itemListElement: [
        { "@type": "ListItem", position: 1, name: "Accueil", item: absoluteUrl("index.html") },
        { "@type": "ListItem", position: 2, name: "Blog", item: absoluteUrl("blog.html") },
        { "@type": "ListItem", position: 3, name: post.title, item: absoluteUrl(output) }
      ] }
    ]
  };
  const body = `    <article class="article article-${kindOf(post).key}">
      <header class="article-header">
        <div class="container article-narrow">
          <nav class="breadcrumbs" aria-label="Fil d'Ariane"><a href="${prefix}">Accueil</a><span aria-hidden="true">/</span><a href="${prefix}blog.html">Blog</a></nav>
          <p class="post-meta"><a class="post-kind-link" href="${prefix}blog.html?type=${kindOf(post).key}">${kindBadge(post)}</a><span>Publié le <time datetime="${post.date}">${formatDateFr(post.date)}</time></span>${updated}${renderAuthor(post, prefix)} · <span>${escapeHtml(post.reading_time)}</span></p>
          <h1>${escapeHtml(post.title)}</h1>
          ${renderParcoursStrip(parcours, prefix)}${renderNewsNote(post)}
        </div>
      </header>
      <div class="container article-layout">
        ${toc ? `<aside class="article-aside">${toc}</aside>` : ""}
        <div class="article-body prose">
${content}
          ${renderParcoursNext(parcours, prefix)}
          ${renderSeries(series, prefix)}
          <aside class="article-cta" aria-labelledby="article-cta-title">
            <h2 id="article-cta-title">Besoin d'un coup de main&nbsp;?</h2>
            <p>${escapeHtml(post.contact_context)}</p>
            <div class="article-cta-actions">
              <a class="btn btn-primary" href="${prefix}contact.html?sujet=${encodeURIComponent(post.contact_sujet)}">${escapeHtml(post.contact_label)}</a>
              <a class="link" href="${prefix}${escapeHtml(post.service_url)}">${escapeHtml(post.service_label)}</a>
            </div>
          </aside>
        </div>
      </div>
      ${related.length ? `<section class="section section-tight" aria-labelledby="related-title"><div class="container"><h2 id="related-title" class="h-small">À lire aussi</h2><ul class="post-list">${related.map((other) => postCard(other, prefix)).join("")}</ul></div></section>` : ""}
    </article>`;
  return renderPage({
    meta: { title: post.seo_title || `${post.title} · PPR-Solution`, description: post.meta_description, output, nav: "blog", type: "article", published: post.date, updated: post.updated, schema },
    body, prefix
  });
}

/* ---------- Pages ---------- */

function loadPages() {
  const dir = path.join(ROOT, "src", "pages");
  return fs.readdirSync(dir).filter((f) => f.endsWith(".html")).sort().map((file) => {
    const source = fs.readFileSync(path.join(dir, file), "utf8");
    const match = source.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$/);
    if (!match) throw new Error(`ERROR page "${file}": frontmatter YAML manquant`);
    const meta = YAML.parse(match[1]);
    for (const key of Object.keys(meta)) if (!PAGE_FIELDS.has(key)) throw new Error(`ERROR page "${file}": champ inconnu ${key}`);
    for (const key of ["title", "description", "output"]) if (!meta[key]) throw new Error(`ERROR page "${file}": champ obligatoire ${key}`);
    return { file, meta, body: match[2] };
  });
}

function renderSitemap(pages, posts) {
  const urls = pages.filter((p) => p.meta.sitemap !== false && p.meta.robots !== "noindex").map((p) => ({ loc: absoluteUrl(p.meta.output) }));
  urls.push({ loc: absoluteUrl("blog.html") });
  posts.forEach((post) => urls.push({ loc: absoluteUrl(`blog/${post.slug}/index.html`), lastmod: post.updated || post.date }));
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map((u) => `  <url><loc>${u.loc}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ""}</url>`).join("\n")}\n</urlset>\n`;
}

function build(root = ROOT) {
  const sources = loadPosts(root, preparePost);
  const posts = sources.map((s) => s.post).sort((a, b) => b.date.localeCompare(a.date) || a.slug.localeCompare(b.slug));
  const outputs = new Map();

  for (const pageSource of loadPages()) {
    const body = pageSource.body.replace("<!-- build:latest-posts -->", latestPosts(posts));
    outputs.set(pageSource.meta.output, renderPage({ meta: pageSource.meta, body, prefix: pageSource.meta.prefix || "" }));
    pageSource.pageMeta = pageSource.meta;
  }
  outputs.set("blog.html", renderBlogIndex(posts));
  for (const post of posts) outputs.set(`blog/${post.slug}/index.html`, renderArticle(post, posts));
  outputs.set("sitemap.xml", renderSitemap(loadPages(), posts));

  // Valide les liens internes des articles, y compris vers les pages générées.
  for (const source of sources) {
    for (const link of source.links) checkTarget(link, source.filename, root, outputs, `blog/${source.post.slug}/index.html`);
  }

  for (const [relative, content] of outputs) {
    const target = path.join(root, relative);
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, content, "utf8");
  }
  return outputs;
}

if (require.main === module) {
  try {
    const outputs = build();
    console.log(`${outputs.size} fichiers générés.`);
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}

module.exports = { build, headingSlug, addHeadingIds, countWords, preparePost };
