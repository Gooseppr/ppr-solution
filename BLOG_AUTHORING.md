# Écrire et publier un article

Adapté du guide de l'ancien site PPR-Solution. Le générateur est le même principe : Markdown + frontmatter YAML strict → pages HTML statiques, sans JavaScript côté lecteur.

## Où écrire

Un fichier par article : `content/blog/<slug>.md`. Le nom du fichier doit être égal au slug. Ne jamais modifier les fichiers générés (`blog.html`, `blog/<slug>/index.html`, `index.html`, `sitemap.xml`).

```bash
npm run build
```

```bash
npm test
```

Puis relire en local (`npm run serve`) et commiter le Markdown **et** les fichiers générés.

## Frontmatter

```yaml
---
title: "Titre de l'article"
slug: "titre-de-l-article"
description: "Résumé visible sur les cartes (1 à 2 phrases)."
meta_description: "Description pour les moteurs de recherche (≈ 150 caractères)."
date: "2026-11-01"
updated: "2026-11-05"            # facultatif
category: "Formation"            # "Formation", "Guide pratique" ou "Actualité" (voir « Types d'articles »)
tags: ["PHP", "Sécurité"]
service:                         # facultatif : prestation liée
  url: "prestations.html#php"
  label: "Prestation : PHP et compatibilité"
contact:                         # facultatif : bouton d'action contextuel
  label: "Faire vérifier ma version PHP"
  context: "Phrase d'accompagnement au-dessus du bouton."
  sujet: "php"                   # hebergement, php, dns, https, migration, configuration, autre
seo_title: "Titre court pour les résultats de recherche"  # facultatif, 70 caractères max ; remplace la balise <title>, le H1 reste `title`
author:                          # facultatif : uniquement avec des informations confirmées
  name: "Prénom Nom"
  role: "Rédaction"              # "Rédaction" ou "Relecture technique" ; lien automatique vers a-propos.html
---
```

Tout champ inconnu fait échouer le build (pour détecter les fautes de frappe).

Le bloc « À lire aussi » est choisi automatiquement : d'abord les articles de la même prestation ou qui partagent une étiquette, puis ceux de la même famille (assistance web ou contenu sans prestation), puis les plus récents. Des `tags` précis améliorent donc les suggestions.

## Corps de l'article

- Le premier paragraphe devient le chapô : il répond directement à la question du titre.
- Titres `##`, `###`, `####` sans sauter de niveau. Pas de `#` (le titre génère le H1). Un sommaire apparaît dès 3 sections `##`.
- Liens internes depuis la racine logique, sans `/` initial : `[prestation](prestations.html#php)`, `[article](blog/autre-slug/)`. Ils sont vérifiés au build.
- Encadrés : une citation dont le premier paragraphe est **À retenir**, **Note**, **Attention** (encadré ambre), **Limite** ou **Exemple**.
- Tableau avec légende accessible :

```markdown
:::table Légende du tableau
| Colonne | Colonne |
| --- | --- |
| **En-tête de ligne** | valeur |
:::
```

- Réglages techniques : fenêtre de configuration, une ligne par réglage au format `réglage = valeur | explication` :

```markdown
:::config php.ini
memory_limit = 256M | Mémoire maximale qu'un script PHP peut utiliser.
:::
```

- Les blocs de code (```` ``` ```` ou indentation de 4 espaces) sont **refusés** par le build : utiliser `:::config` ou du texte.
- Le HTML brut est désactivé : il s'affiche comme du texte.

## Types d'articles

Chaque article a un type, affiché en badge sur les cartes et en tête d'article, et proposé comme filtre sur la page Blog (`blog.html?type=formation|guide|news`).

- **Formation** : explique une notion durable (comment fonctionne un site, un réseau, un format), schémas à l'appui. Ne dépend ni d'une date ni d'un incident.
- **Guide pratique** : part d'un problème ou d'une décision concrète (un symptôme, un message d'erreur, un email de l'hébergeur) et mène à une solution. Souvent lié à une prestation.
- **Actualité** : un événement daté (faille, réforme, changement d'un prestataire). Une note en tête d'article rappelle la date à laquelle la situation est décrite (`updated`, sinon `date`).

## Parcours de formation

Un parcours regroupe des articles « Formation » dans un **ordre pédagogique numéroté** (à la différence des séries). Il est déclaré dans `scripts/build.js`, constante `PARCOURS`. Une étape sans `slug` est affichée « à venir » ; quand l'article est publié, ajouter son `slug` à l'étape. Le parcours apparaît en tête du blog, et chaque article du parcours reçoit un bandeau « Étape n sur N » et un encart « Étape suivante ». Un slug introuvable fait échouer le build.

## Séries d'articles

Une série (par exemple « Facturation électronique ») est déclarée dans `scripts/build.js`, constante `SERIES`, par la liste de ses slugs **dans l'ordre de publication**. Chaque article de la série reçoit en fin de texte un encart « Dans cette série » avec l'article précédent et le suivant, **sans numéro** (l'ordre de publication peut différer du plan éditorial). Pour ajouter un article à une série, ajouter son slug à la fin de la liste. Un slug introuvable fait échouer le build.

## Règles éditoriales (articles d'actualité)

1. Vérifier chaque fait sur la **source primaire** (php.net, CERT-FR, CISA, annonce officielle de l'hébergeur) et noter la date.
2. Ne jamais présenter une faille propre à une configuration précise comme un risque pour tous les sites.
3. Distinguer ce que le lecteur peut vérifier lui-même et ce qui relève de l'hébergeur.
4. Donner réellement l'information utile ; la conversion vient de la confiance, pas de la rétention.
5. Terminer par une section `## Sources` avec des liens.
