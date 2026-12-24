# Charte des schémas pédagogiques

Règles communes à tous les schémas des articles (Formation, Guide pratique, Actualité). Elles complètent la [direction artistique](DIRECTION-ARTISTIQUE.md) et s'appliquent aux schémas insérés avec `:::schema` (voir [BLOG_AUTHORING.md](../BLOG_AUTHORING.md)).

## 1. Principe : un schéma explique une seule chose

- Chaque schéma répond à une question précise (« que fait un reverse proxy ? »). S'il en traite deux, on le coupe en deux schémas.
- Le dessin montre les **acteurs**, les **échanges** et l'**ordre** des étapes. Les détails (en-têtes, réglages, exceptions) vont dans le texte, une note ou un autre schéma.
- Avant d'ajouter un élément, se demander s'il aide à comprendre la question du schéma. Sinon, il sort.
- Les schémas sont statiques pour l'instant. Une version animée pourra venir plus tard.

## 2. Format

- Largeur 720 px (viewBox `0 0 720 H`), hauteur selon le contenu (380 à 400 px en général).
- Planche ivoire `#F8F7F3` à coins arrondis (24 px), quadrillage léger `#EFEDE6` de 24 px.
- En-tête : balise en vermillon (`<sujet>`, IBM Plex Mono 11,5 px), titre (19 px, 600), sous-titre d'une ligne en gris.
- Pied : une ligne grise de 10,5 px au plus (adresses d'exemple, précision utile).
- Les **étapes numérotées sont écrites dans l'article**, sous le schéma, et non dans le SVG : elles restent lisibles sur téléphone et indexables.
- `<title>` et `<desc>` obligatoires : la description raconte le schéma en phrases complètes, pour les lecteurs d'écran.

## 3. Formes

| Élément | Forme |
| --- | --- |
| Zone (réseau, hébergement, Internet) | Rectangle à bord pointillé gris, titre et sous-titre en haut à gauche |
| Intermédiaire (proxy, résolveur, Nginx) | Capsule rose `#FBE3DC`, bord vermillon `#B8391F` |
| Serveur | Boîte blanche avec deux tiroirs et leurs voyants verts |
| Service ou site distant | Boîte blanche à coins arrondis |
| Acteur (poste, visiteur, navigateur, hébergement…) | L'icône de la planche qui porte son nom, à 80 px |
| Élément en panne ou en cause | Fond ambre `#F6E7C4`, bord `#8A5A00`, pastille « ! » |

Le vermillon ne signifie jamais « erreur » ; l'ambre signale le problème.

**Un acteur, l'icône à son nom.** Chaque acteur nommé dans un schéma utilise l'icône de la planche (`scripts/schemas/icones.py`) qui porte ce nom : « Navigateur » prend l'icône Navigateur, « Poste » l'icône Poste de travail, « Visiteurs » l'icône Visiteurs. Si aucune icône ne convient, on en propose une nouvelle sur la planche avant de l'utiliser.

## 4. Flux et flèches

- Une flèche = un échange. Pointe pleine triangulaire, trait de 1,5 px qui s'arrête juste avant la forme visée.
- Requête : trait plein encre, au-dessus. Réponse : pointillés verts `#1E6B45`, en dessous, parallèle. Problème (redirection en boucle, serveur écarté) : ambre.
- Les liaisons sont **droites et alignées** dès que possible ; une courbe seulement pour une bifurcation (un load balancer vers plusieurs serveurs).
- Aucune ligne ne traverse une forme ou un texte.
- L'information qui voyage (une adresse, un nom de domaine) est une **étiquette** posée sur le trait : capsule sombre en IBM Plex Mono 11 px, verte pour une réponse, ambre pour un problème.

## 5. Repères et textes

- Repères d'étape : cercle blanc de 18 px, bord et chiffre vermillon, placé au-dessus ou au-dessous du flux qu'il désigne. Les mêmes numéros ouvrent la liste d'étapes de l'article.
- Polices : IBM Plex Sans pour les libellés, IBM Plex Mono pour les valeurs techniques (adresses, fichiers). Rien en dessous de 10 px.
- Légendes courtes sous les formes (deux lignes de 11 px au plus).
- Termes connus gardés en anglais : forward proxy, reverse proxy, load balancer.

## 6. Exactitude

- Adresses IP de documentation uniquement (RFC 5737 : `192.0.2.x`, `198.51.100.x`, `203.0.113.x`) et adresses privées `10.x`.
- Domaines d'exemple : `votre-site.fr`, `exemple.org`.
- Aucun nom de fournisseur réel sauf si l'article en parle explicitement.

## 7. Fabrication

Les schémas sont produits par `scripts/schemas/gen_schemas.py` (Python 3, sans dépendance), qui contient les briques ci-dessus (zones, capsules, serveurs, ordinateurs, flèches, étiquettes, repères). Ajouter un schéma = ajouter une fonction, puis lancer :

`python3 scripts/schemas/gen_schemas.py assets/img/blog`

Relire le rendu dans un navigateur avant de commiter.
