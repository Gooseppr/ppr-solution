# Positionnement de PPR-Solution

Document de référence interne. Il fixe la mission, les règles de choix des solutions proposées aux clients et la façon de faire évoluer le site. Il complète [`REGLES-REDACTION.md`](REGLES-REDACTION.md) (articles) et [`DIRECTION-ARTISTIQUE.md`](DIRECTION-ARTISTIQUE.md) (identité visuelle).

Rédigé le 5 décembre 2026, à partir des échanges avec le propriétaire. À tenir à jour à chaque décision.

## 1. Mission

Rendre les technologies existantes accessibles et économiquement avantageuses pour les personnes et les petites structures qui n'ont pas le temps ou les compétences pour les exploiter elles-mêmes.

PPR-Solution n'est attaché à aucun fournisseur. Il part du besoin réel, sélectionne les outils existants (grands écosystèmes, petits services spécialisés, logiciels libres, capacités natives du navigateur, données publiques), les assemble et les met en place. **Ce qui est vendu, c'est cette capacité d'identifier, de choisir, d'intégrer et, si besoin, de maintenir** ; pas un abonnement, un hébergement ou un logiciel.

Les outils gratuits ou peu coûteux sont privilégiés quand ils sont adaptés, mais la gratuité n'est jamais une fin en soi (voir § 3).

## 2. Domaines d'intervention

Cinq domaines qui partagent le même socle technique. Ce sont des directions, pas cinq offres commerciales distinctes : une offre n'est publiée que lorsqu'elle est testée et que PPR-Solution sait l'exécuter de manière fiable.

1. **Hébergement et infrastructure web** : coût d'hébergement, migration, DNS, certificats, sites statiques, diagnostic (existant : site, PPR-Diagnostic).
2. **Automatisation** : tâches planifiées, génération de documents, notifications, synchronisation.
3. **Intégration de services** : faire communiquer formulaires, tableurs, messageries, API et logiciels existants plutôt que tout redévelopper.
4. **Documents et données** : XML, PDF, CSV, conversion, contrôle ; la facturation électronique s'inscrit ici (série d'articles publiée).
5. **Supervision** : surveillance de disponibilité, alertes, rapports automatiques.

## 3. Charte de sélection des solutions

Avant de proposer une solution, vérifier dans l'ordre :

1. **Adéquation** : fait-elle réellement ce dont le client a besoin ?
2. **Simplicité** : existe-t-il une solution avec moins de composants ?
3. **Coût total** : l'économie reste-t-elle réelle une fois l'intégration et la maintenance comptées ? Remplacer un hébergement peu coûteux par six services gratuits est souvent une mauvaise affaire.
4. **Fiabilité** : le niveau de disponibilité convient-il à l'activité du client ?
5. **Sécurité et confidentialité** : les données et les accès sont-ils protégés ?
6. **Réversibilité** : le client peut-il récupérer ses données et changer de fournisseur ?
7. **Autonomie** : le client reste-t-il propriétaire de ses comptes ?
8. **Conformité** : les conditions d'utilisation et les licences autorisent-elles cet usage, y compris commercial ?

Avant de développer quoi que ce soit, se demander successivement si le besoin est couvert par une capacité native (navigateur, système), une bibliothèque existante, une API ou des données publiques, un écosystème déjà utilisé par le client ; un développement ou une infrastructure dédiés ne viennent qu'en dernier.

### Règles impératives

- **Les comptes appartiennent au client.** Chaque service (hébergeur, DNS, Google, Cloudflare, planificateur, formulaire…) est ouvert au nom du client ; PPR-Solution y reçoit un accès délégué, retiré en fin de mission. Jamais de service client sur un compte de PPR-Solution.
- **Les données personnelles ne transitent pas par PPR-Solution.** Les réponses d'un formulaire arrivent dans la boîte mail ou le tableur du client ; on travaille sur des exemples anonymisés ou en partage d'écran plutôt qu'en recevant des fichiers (factures, exports clients).
- **Fiche d'inventaire remise à chaque client** : services utilisés, compte titulaire, rôle de chaque service, limites des offres gratuites, procédure d'export et de changement de fournisseur. Elle garantit la réversibilité.
- **Aucune garantie sur les offres de tiers.** PPR-Solution garantit la mise en place, pas la pérennité, la gratuité ni la disponibilité des services de tiers. Une maintenance facultative est proposée à ceux qui veulent un suivi.

## 4. Héberger un site statique

Concerne les sites vitrines, portfolios et sites d'information sans application côté serveur. Le code reste dans un dépôt GitHub (public ou privé) dans tous les cas ; seul le service qui publie le site change.

### Ce que disent les services (vérifié le 5 décembre 2026)

:::table Usage commercial des offres gratuites d'hébergement statique
| Service | Usage commercial sur l'offre gratuite | Limites à connaître | Vérification |
| --- | --- | --- | --- |
| **GitHub Pages** | exclu pour une activité en ligne, une boutique, un site visant à faciliter des transactions ou un logiciel en ligne payant ; un site vitrine sans transaction est une zone grise | 100 Go de bande passante par mois et 10 publications par heure (limites souples) ; pas de mot de passe ni de carte bancaire | texte de GitHub obtenu par recherche (page non lisible directement) |
| **Cloudflare Pages** | aucune restriction trouvée dans la documentation ; d'après le forum Cloudflare, les conditions des offres gratuites n'excluent que la collecte de cartes bancaires (texte des conditions à lire) | 500 publications par mois, 20 000 fichiers, 25 Mio par fichier, 100 projets par compte ; pas de support direct ni d'engagement de disponibilité ; **domaine principal (sans www) : le domaine doit être géré par Cloudflare (serveurs DNS changés)** ; un sous-domaine (www) se branche par un simple enregistrement CNAME | documentation officielle lue directement (limites, domaines personnalisés) |
| **Netlify** | autorisé selon ses propres pages ; revente de l'offre gratuite exclue | 300 crédits par mois, 15 crédits par mise en production (environ 20 par mois) ; mise hors ligne à crédits épuisés : **à vérifier** | via la recherche |
| **Vercel Hobby** | **non** : usage personnel et non commercial uniquement | offre payante nécessaire pour un site commercial | via la recherche (conditions générales) |
:::

Texte de référence de GitHub (page « GitHub Pages limits ») : « GitHub Pages is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS). »

### Règle d'usage de GitHub Pages pour un site commercial

La zone grise est exploitée **tant que le site reste une pure vitrine** :

- pas de paiement, de boutique, de réservation payante ni de vente de produits numériques ;
- pas de compte client ni de connexion ;
- un formulaire de contact uniquement, sans données sensibles ;
- un trafic modeste.

Dès qu'un de ces points change, le site migre (en général vers Cloudflare Pages). L'argument solide est l'absence de transaction ; le caractère « test » ou personnel d'un projet n'en est pas un, car ce qui compte est ce que le site fait et affiche.

Le risque est surtout réversible : un site statique se republie ailleurs rapidement, sans perte de données.

### Choix pour un client

- **Indépendant ou très petite structure qui veut le plus simple** : GitHub Pages possible, **avec la zone grise expliquée par écrit** et acceptée par le client.
- **Entreprise attachée à la pérennité de son site, ou dont les DNS sont déjà chez Cloudflare** : Cloudflare Pages par défaut.
- **DNS gérés ailleurs (registraire, hébergeur)** : Cloudflare Pages implique de transférer la gestion DNS du domaine à Cloudflare pour l'adresse sans www ; à chiffrer et à expliquer (risque sur la messagerie et les autres enregistrements, voir l'article sur les domaines répartis entre prestataires).
- **Jamais Vercel Hobby** pour un site commercial.

### Site de PPR-Solution

Reste sur GitHub Pages : il ne réalise aucune transaction. Plan de repli documenté : Cloudflare Pages connecté au même dépôt. Points à traiter le jour de la migration : DNS du domaine aujourd'hui chez le registraire (transfert de gestion vers Cloudflare pour l'adresse sans www), messagerie à préserver, fichier `CNAME` du dépôt, redirection www.

## 5. Données personnelles (RGPD)

Principes de travail, à faire relire par un juriste avant d'en tirer des clauses contractuelles :

- les données personnelles des clients du client vont **directement** dans les outils du client ;
- quand PPR-Solution intervient dans les comptes d'un client, il agit en **sous-traitant** : un écrit doit fixer la mission, la confidentialité, la sécurité et la suppression des accès en fin de mission (la CNIL publie un guide et des clauses types) ;
- la politique de confidentialité du site du client cite les services qui traitent des données (formulaire, protection anti-robot, hébergeur) ; PPR-Solution peut en fournir le texte avec le site ;
- PPR-Diagnostic ne journalise pas les adresses IP ; l'adresse ne sert que de clé de limitation de débit.

## 6. Clauses à prévoir dans les CGV (non modifiées à ce jour)

À rédiger avant la première offre qui les nécessite :

- absence de garantie sur la gratuité, la disponibilité et la pérennité des services de tiers ;
- sous-traitance au sens du RGPD lors des interventions dans les comptes du client ;
- remise de la fiche d'inventaire et réversibilité ;
- maintenance facultative et son périmètre.

## 7. Chiffres et cas réels

- Aucun chiffre inventé ; de préférence aucun chiffre, sinon des ordres de grandeur sourcés.
- Un simulateur d'économies est possible si **le visiteur saisit ses propres chiffres**.
- Les cas réels (clients, y compris de missions freelance, et emploi salarié) sont toujours anonymisés : ni nom, ni outil interne identifiable, ni contenu de tickets ou de données. On publie un scénario générique (« déclencher une analyse automatique à heure fixe »).
- Jamais de clients, d'avis, de certifications ou de partenariats inventés (voir `CLAUDE.md`).

## 8. Référentiel de ressources

Deux listes distinctes :

- **Liste « repérés »** (interne, sans limite) : tout outil ou service découvert, avec sa source de découverte. Aucune affirmation n'en sort tant qu'elle n'est pas vérifiée. Exemple : points relevés dans une vidéo sur les hébergeurs gratuits (mise en veille des serveurs gratuits de Render, conditions de récupération des machines gratuites d'Oracle, mise hors ligne Netlify à crédits épuisés), à vérifier sur les sources officielles.
- **Fiches publiées** : uniquement des outils **testés par PPR-Solution** et vérifiés à la source.

Format d'une fiche publiée :

- le problème résolu, en une phrase ;
- ce que l'outil apporte (✓) et la limite qui compte (⚠) ;
- usage commercial autorisé ou non, avec la source ;
- quotas et conditions utiles ;
- alternatives ;
- date de dernière vérification et sources officielles.

Premières fiches envisagées (outils réellement utilisés) : GitHub Pages ou Cloudflare Pages, Google Apps Script (formulaire), Cloudflare Workers, Cloudflare Turnstile, un service de planification HTTP en ligne, la résolution DNS par HTTPS.

La forme reste propre au site : on peut s'inspirer d'idées vues ailleurs (par exemple rendre une limite visible plutôt que seulement l'écrire), jamais reprendre un contenu ou un visuel.

## 9. Première offre envisagée : réduire le coût d'un site vitrine

À ne publier qu'après validation du périmètre et des clauses du § 6.

- **Pour qui** : propriétaire d'un site vitrine statique ou quasi statique hébergé sur une offre payante surdimensionnée.
- **Ce qui est fait** : audit de l'existant (hébergement, domaine, messagerie, formulaire), choix de l'hébergement selon le § 4, migration, domaine et HTTPS, formulaire sans serveur, fiche d'inventaire.
- **Limites** : pas de garantie sur les offres de tiers ; sites dynamiques (boutique, espace client, application) exclus de cette offre ; messagerie traitée avec précaution.
- **Démonstration possible** : la migration de PPR-Solution le jour où elle a lieu, documentée.

## 10. Visuels et simulations

- Schémas en SVG (du XML écrit à la main), sans bibliothèque côté navigateur.
- Animations en CSS : lues une fois, image finale complète par défaut, respect du réglage « réduire les animations ».
- Simulations en JavaScript natif, alimentées par les chiffres du visiteur.

## 11. Évolution du site, par étapes

1. Ce document (fait).
2. Un paragraphe de positionnement élargi sur l'accueil et la page À propos, sans refonte ; le hero change quand une offre existe.
3. Rubrique « Ressources » avec les six premières fiches.
4. Deux ou trois workflows réellement mis en œuvre (formulaire sans serveur, site statique avec domaine et HTTPS).
5. Première offre (§ 9) et clauses (§ 6).
6. Plus tard : filtres, recherche dans le navigateur, simulateur.

## Sources (consultées le 5 décembre 2026)

- [GitHub Pages limits (GitHub Docs)](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- [GitHub Terms for Additional Products and Features](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features)
- [Cloudflare Pages — Limits](https://developers.cloudflare.com/pages/platform/limits/)
- [Cloudflare Pages — Custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/)
- [Netlify — Credit-based pricing plans](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/)
- [Vercel — Terms of Service](https://vercel.com/legal/terms)
