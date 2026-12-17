/* Contrôles du site généré : build déterministe, liens internes, structure, contenus. */
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const { build } = require("../scripts/build");

const ROOT = path.join(__dirname, "..");
const outputs = build(ROOT);
const htmlFiles = [...outputs.keys()].filter((f) => f.endsWith(".html"));

test("le build est déterministe", () => {
  const second = build(ROOT);
  for (const [file, content] of outputs) assert.strictEqual(second.get(file), content, file);
});

test("tous les liens et ressources internes existent", () => {
  for (const file of htmlFiles) {
    const html = outputs.get(file);
    for (const [, attr] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
      if (/^(https?:|mailto:|#|data:)/.test(attr)) continue;
      const [rawPath, fragment] = attr.split("#");
      const clean = rawPath.split("?")[0];
      let target = path.normalize(path.join(path.dirname(file), clean));
      if (clean === "" ) target = file;
      if (clean.endsWith("/") || clean === "./" || clean === "../../") target = path.join(target, "index.html");
      const exists = outputs.has(target) || fs.existsSync(path.join(ROOT, target));
      assert.ok(exists, `${file} → ${attr} (${target})`);
      if (fragment && target.endsWith(".html")) {
        const targetHtml = outputs.get(target) || fs.readFileSync(path.join(ROOT, target), "utf8");
        assert.ok(new RegExp(`id="${fragment}"`).test(targetHtml), `${file} → ancre manquante ${attr}`);
      }
    }
  }
});

test("chaque page a un seul h1, un titre et une description uniques", () => {
  const titles = new Set();
  const descriptions = new Set();
  for (const file of htmlFiles) {
    const html = outputs.get(file);
    assert.strictEqual((html.match(/<h1[\s>]/g) || []).length, 1, `${file} : h1`);
    const title = html.match(/<title>([^<]+)<\/title>/)[1];
    const description = html.match(/<meta name="description" content="([^"]+)"/)[1];
    assert.ok(!titles.has(title), `titre dupliqué : ${title}`);
    assert.ok(!descriptions.has(description), `description dupliquée : ${file}`);
    titles.add(title);
    descriptions.add(description);
  }
});

test("production : pages indexables avec canonical, pages internes exclues, robots.txt ouvert", () => {
  const internal = new Set(["styleguide.html", "404.html"]);
  for (const file of htmlFiles) {
    const html = outputs.get(file);
    if (internal.has(file)) {
      assert.match(html, /<meta name="robots" content="noindex, nofollow">/, file);
    } else {
      assert.doesNotMatch(html, /name="robots"/, file);
      assert.match(html, /<link rel="canonical" href="https:\/\/ppr-solution\.fr\/[^"]*">/, file);
      assert.doesNotMatch(html, /Préproduction/, file);
    }
  }
  const robots = fs.readFileSync(path.join(ROOT, "robots.txt"), "utf8");
  assert.match(robots, /Allow: \//);
  assert.match(robots, /Sitemap: https:\/\/ppr-solution\.fr\/sitemap\.xml/);
  const sitemap = outputs.get("sitemap.xml");
  assert.doesNotMatch(sitemap, /styleguide|404/);
});

test("CTA : « Décrire mon problème » réservé au hero, « Obtenir de l'aide » dans le menu", () => {
  for (const file of htmlFiles) {
    const html = outputs.get(file);
    const count = (html.match(/>(?:<[^>]+><\/span>)?Décrire mon problème</g) || []).length;
    assert.ok(count === (file === "index.html" ? 1 : 0), `${file} : ${count} bouton(s)`);
    assert.match(html, /class="btn btn-primary btn-sm" href="[^"]*contact\.html"[^>]*>Obtenir de l'aide</, file);
  }
});

test("aucune référence obsolète à l'ancien site XML ni secret", () => {
  for (const file of htmlFiles) {
    const html = outputs.get(file);
    assert.doesNotMatch(html, /gooseppr\.github\.io|S1000D|script\.google\.com\/macros\/s\/AKfycbxF8eV/i, file);
    assert.doesNotMatch(html, /gregoire\.elmacin@/i, file);
  }
});

test("le formulaire de contact garde ses champs obligatoires et son piège à robots", () => {
  const html = outputs.get("contact.html");
  for (const name of ["name", "email", "message", "sujet", "site", "hebergeur", "website"]) {
    assert.match(html, new RegExp(`name="${name}"`), name);
  }
  assert.strictEqual((html.match(/\srequired[\s>]/g) || []).length, 3);
  for (const sujet of ["hebergement", "php", "dns", "https", "migration", "configuration", "facturation", "autre"]) {
    assert.match(html, new RegExp(`value="${sujet}"`), sujet);
  }
});

test("sécurité et partage : CSP, referrer et image de partage sur chaque page", () => {
  const crypto = require("node:crypto");
  for (const file of htmlFiles) {
    const html = outputs.get(file);
    const csp = html.match(/<meta http-equiv="Content-Security-Policy" content="([^"]+)">/);
    assert.ok(csp, `${file} : CSP absente`);
    assert.match(csp[1], /object-src 'none'/);
    // Chaque script en ligne exécutable doit être autorisé par son empreinte.
    for (const [, code] of html.matchAll(/<script>([\s\S]*?)<\/script>/g)) {
      const hash = crypto.createHash("sha256").update(code).digest("base64");
      assert.ok(csp[1].includes(`'sha256-${hash}'`), `${file} : script en ligne non autorisé par la CSP`);
    }
    assert.match(html, /<meta name="referrer" content="strict-origin-when-cross-origin">/, file);
    assert.match(html, /<meta property="og:image" content="https:\/\/ppr-solution\.fr\/assets\/img\/og-default\.png">/, file);
  }
  assert.ok(fs.existsSync(path.join(ROOT, "assets/img/og-default.png")));
});

test("articles : blocs de code refusés, fenêtre :::config rendue et échappée", () => {
  const { renderMarkdown } = require("../scripts/blog-markdown");
  assert.throws(() => renderMarkdown("Intro.\n\n```ini\nx = 1\n```\n", "t.md", ROOT), /code blocks are not allowed/);
  assert.throws(() => renderMarkdown("Intro.\n\n    code indenté\n", "t.md", ROOT), /code blocks are not allowed/);
  const { html } = renderMarkdown("Intro.\n\n:::config php.ini\nmemory_limit = 256M | Mémoire <maximale>\n:::\n", "t.md", ROOT);
  assert.match(html, /class="config-window"/);
  assert.match(html, /<span class="config-key">memory_limit<\/span><span class="config-value">256M<\/span>/);
  assert.match(html, /Mémoire &lt;maximale&gt;/);
  assert.match(html, /<span class="config-kind">exemple de réglages<\/span>/);
  // Extrait de fichier : libellé facultatif, balises XML échappées, jamais interprétées.
  const extrait = renderMarkdown("Intro.\n\n:::config facture.xml | extrait de fichier\n<cbc:ID> = FAC-2026-001 | Numéro <unique> de la facture\n:::\n", "t.md", ROOT).html;
  assert.match(extrait, /<span class="config-file">facture\.xml<\/span><span class="config-kind">extrait de fichier<\/span>/);
  assert.match(extrait, /<span class="config-key">&lt;cbc:ID&gt;<\/span>/);
  assert.doesNotMatch(extrait, /<cbc:ID>/);
  assert.throws(() => renderMarkdown("Intro.\n\n:::config a.xml | b | c\nx = 1 | y\n:::\n", "t.md", ROOT), /:::config header/);
});

test("typographie : pas d'espace sécable avant : ; ! ? » dans le texte des pages", () => {
  for (const file of htmlFiles) {
    const text = outputs.get(file)
      .replace(/<(script|style|code|pre|textarea)\b[\s\S]*?<\/\1>/g, "")
      .replace(/<[^>]+>/g, "");
    const bad = text.match(/.{0,20} [:;!?»]/);
    assert.ok(!bad, `${file} : espace sécable dans « ${bad && bad[0]} »`);
  }
});

test("série facturation électronique : précédent et suivant dans l'ordre de publication, sans numéro", () => {
  const html = (slug) => outputs.get(`blog/${slug}/index.html`);
  const series = (slug) => html(slug).match(/<nav class="article-series"[\s\S]*?<\/nav>/)?.[0] || "";
  const first = series("facturation-electronique-tpe-2026-2027");
  assert.match(first, /Article suivant/);
  assert.doesNotMatch(first, /Article précédent/);
  assert.match(first, /href="\.\.\/\.\.\/blog\/factur-x-ubl-cii-formats-facture-electronique\/"/);
  const middle = series("facture-electronique-rejetee");
  assert.match(middle, /Article précédent<\/span><a href="\.\.\/\.\.\/blog\/factur-x-ubl-cii-formats-facture-electronique\/"/);
  assert.match(middle, /Article suivant<\/span><a href="\.\.\/\.\.\/blog\/logiciel-facturation-format-incompatible\/"/);
  const last = series("norme-en-16931-facture-electronique");
  assert.match(last, /Article précédent/);
  assert.doesNotMatch(last, /Article suivant/);
  for (const block of [first, middle, last]) assert.doesNotMatch(block, /\b\d+\s*(sur|\/)\s*\d+\b|article\s+\d/i);
  // Hors série : pas d'encart.
  assert.doesNotMatch(html("site-page-blanche"), /class="article-series"/);
});

test("articles : title court, À lire aussi sur le même sujet, pas de renvoi vers un article à venir", () => {
  const { loadPosts } = require("../scripts/blog-markdown");
  const posts = loadPosts(ROOT, (post) => post).map(({ post }) => post);
  const bySlug = new Map(posts.map((post) => [post.slug, post]));
  for (const post of posts) {
    const html = outputs.get(`blog/${post.slug}/index.html`);
    const title = html.match(/<title>([^<]+)<\/title>/)[1].replace(/&#39;/g, "'").replace(/&amp;/g, "&");
    assert.ok(title.length <= 75, `${post.slug} : title de ${title.length} caractères`);
    assert.doesNotMatch(post.content_html, /prochain article/i, `${post.slug} : renvoi vers un article à venir`);
    const related = html.split('id="related-title"')[1] || "";
    for (const [, slug] of related.matchAll(/href="\.\.\/\.\.\/blog\/([^/]+)\//g)) {
      const other = bySlug.get(slug);
      const hasService = (item) => item.service_url !== "prestations.html";
      const shares = other.tags.some((tag) => post.tags.includes(tag)) || hasService(post) === hasService(other);
      assert.ok(shares, `${post.slug} : « À lire aussi » propose ${slug}, sans sujet commun`);
    }
  }
});
