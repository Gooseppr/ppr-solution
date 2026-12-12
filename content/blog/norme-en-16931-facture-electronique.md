---
title: "Norme EN 16931 : les règles derrière la facture électronique, expliquées simplement"
seo_title: "Norme EN 16931 : la facture électronique expliquée simplement"
slug: "norme-en-16931-facture-electronique"
description: "La norme européenne EN 16931 décrit ce que contient une facture électronique et les règles que ses informations doivent respecter, quel que soit le format du fichier. Ce qu'elle contient, comment elle se traduit en UBL ou CII, et ce qu'une validation garantit vraiment."
meta_description: "Norme EN 16931 expliquée simplement : modèle de la facture, termes BT et groupes BG, règles de gestion, contrôles successifs, règles françaises, versions 2017 et 2026."
date: "2026-12-04"
category: "Guide"
tags: ["Facturation électronique", "Norme", "EN 16931"]
contact:
  label: "Poser une question sur la conformité d'un fichier"
  context: "Un fichier de facture est refusé et vous ne savez pas quelle règle il enfreint ? Décrivez le message affiché, sans nous envoyer la facture : nous vous dirons si la question paraît technique et comment l'aborder."
  sujet: "autre"
---

La norme européenne EN 16931 décrit le contenu d'une facture électronique : quelles informations elle comporte, lesquelles sont obligatoires, et quelles règles elles doivent respecter, par exemple des totaux qui tombent juste. Elle ne dit pas comment écrire le fichier : c'est le rôle des formats UBL et CII, qui traduisent chacun ce modèle à leur manière. C'est pourquoi un fichier peut être lisible et bien construit, et pourtant refusé : ses informations ne respectent pas les règles du modèle.

> **En bref**
>
> - La norme EN 16931 est une liste commune des informations d'une facture, chacune avec un identifiant (BT-1 pour le numéro, BT-112 pour le total toutes taxes comprises…).
> - Elle fixe aussi des règles : informations obligatoires, calculs, codes autorisés.
> - UBL et CII traduisent ce modèle en fichiers ; Factur-X contient du CII.
> - La France ajoute ses propres exigences : certaines informations facultatives dans la norme y deviennent obligatoires.
> - Une validation réussie prouve que le fichier respecte les règles vérifiables, pas que la facture est juste commercialement.

Cet article termine notre série sur la facturation électronique. Les formats sont présentés dans [Factur-X, UBL et CII : comprendre les trois formats](blog/factur-x-ubl-cii-formats-facture-electronique/), et les rejets dans [Facture électronique rejetée : comprendre le message et trouver la cause](blog/facture-electronique-rejetee/).

## Deux logiciels, deux façons d'écrire la même facture

Imaginez deux logiciels de facturation conçus par deux éditeurs différents. Le premier appelle le montant final « Total TTC », le second « Net à payer » ; l'un écrit la date « 20/11/2026 », l'autre « 2026-11-20 » ; l'un range le SIREN du client dans sa fiche, l'autre dans un champ libre. Pour une personne, ces différences ne posent aucun problème. Pour deux logiciels qui doivent échanger des factures sans intervention humaine, elles empêchent tout échange fiable.

Il faut donc s'accorder sur deux choses : **ce que contient** une facture, et **comment l'écrire** dans un fichier. La norme EN 16931 règle la première question, les formats UBL et CII la seconde.

## Une norme pour se comprendre : le modèle

> **Définition : modèle sémantique**
>
> Une liste qui décrit ce que signifie chaque information d'un document, indépendamment de la façon de l'écrire. « Sémantique » veut dire « qui concerne le sens ».

Le modèle de la norme EN 16931 répond, pour chaque information d'une facture, à quatre questions : comment elle s'appelle, ce qu'elle signifie, si elle est obligatoire, et si elle peut apparaître plusieurs fois. Il a été conçu pour les échanges de factures en Europe, sans dépendre d'un logiciel, d'un pays ou d'un format de fichier.

Image du quotidien : c'est un formulaire officiel vierge. Il définit les cases et leur sens ; UBL et CII sont deux façons de reproduire ce formulaire sur papier, avec une mise en page différente.

## Les termes et groupes de la norme

> **Définition : terme métier (BT) et groupe (BG)**
>
> Chaque information de la facture est un terme métier, noté BT suivi d'un numéro (Business Term). Les informations qui vont ensemble forment un groupe, noté BG (Business Group), par exemple toutes celles qui décrivent le vendeur.

Voici la facture fictive d'Atelier Martin décrite avec quelques termes de la norme. Chaque ligne donne l'identifiant, la valeur, puis ce qu'elle signifie.

:::config facture-atelier-martin | lue avec les termes de la norme
BT-1 = FAC-2026-001 | Le numéro de la facture.
BT-2 = 2026-11-20 | La date d'émission.
BT-3 = 380 | Le type de document : 380 désigne une facture commerciale (un avoir a un autre code).
BT-5 = EUR | La devise, écrite avec son code international.
BT-27 = Atelier Martin | Le nom du vendeur, dans le groupe BG-4 qui décrit le vendeur.
BT-44 = société cliente | Le nom de l'acheteur, dans le groupe BG-7 qui décrit l'acheteur.
BT-109 = 1000.00 | Le total hors taxes, dans le groupe BG-22 des totaux du document.
BT-110 = 200.00 | Le montant total de la TVA.
BT-112 = 1200.00 | Le total toutes taxes comprises.
:::

Le modèle précise aussi combien de fois chaque information peut apparaître :

:::table Obligatoire, facultatif, répétable : quelques exemples
| Information | Dans la norme | Ce que cela veut dire |
| --- | --- | --- |
| **Numéro de facture (BT-1)** | obligatoire, une seule fois | toute facture en a un, et un seul |
| **Lignes de la facture (BG-25)** | obligatoires, une ou plusieurs | au moins une ligne décrit ce qui est vendu |
| **Identifiant légal de l'acheteur (BT-47)** | facultatif | la norme ne l'impose pas ; en France, le SIREN du client est devenu une mention obligatoire |
:::

Ce dernier exemple montre comment la France complète la norme européenne : une information facultative pour la norme peut devenir obligatoire dans un pays.

## Du modèle au fichier : UBL et CII

Le modèle dit **quoi** ; les formats disent **comment**. Pour chaque terme métier, UBL et CII indiquent la balise qui le contient. Le numéro de facture BT-1 est rangé dans la balise `cbc:ID` en UBL, et dans `ram:ID` en CII. Le total toutes taxes comprises BT-112 est dans `cbc:TaxInclusiveAmount` en UBL et dans `ram:GrandTotalAmount` en CII.

Grâce à ce modèle commun, une facture peut passer d'un format à l'autre sans perdre son sens, à condition de respecter la correspondance de chaque terme. Le [deuxième article de la série](blog/factur-x-ubl-cii-formats-facture-electronique/) montre la facture d'Atelier Martin dans les deux formats.

## Les règles de gestion

La norme ne se contente pas de lister des informations. Elle fixe des règles que ces informations doivent respecter, quel que soit le format. On peut les ranger en trois familles.

- **Présence** : une information obligatoire doit être là. Une facture sans numéro, sans date ou sans nom de vendeur ne respecte pas la norme.
- **Calculs** : les montants doivent tomber juste. Le total hors taxes doit correspondre à la somme des lignes, corrigée des remises et frais au niveau de la facture ; le total toutes taxes comprises doit être égal au total hors taxes augmenté de la TVA.
- **Codes et cohérence** : certaines informations doivent utiliser des codes officiels (EUR pour l'euro, 380 pour une facture), et les informations doivent être cohérentes entre elles, par exemple un taux et une catégorie de TVA compatibles.

> **Définition : liste de codes**
>
> Une liste officielle de valeurs autorisées pour une information : les codes des devises, des pays, des types de document ou des catégories de TVA. Un code absent de la liste fait échouer le contrôle.

Dans la norme, chaque règle porte un identifiant, ce qui permet aux messages d'erreur de dire précisément laquelle a échoué. Ces identifiants et leur formulation exacte dépendent de la version des règles appliquée.

> **Exemple**
>
> Atelier Martin facture 1 000 € hors taxes avec une TVA à 20 %. Si le fichier indique un montant de TVA de 210 €, il peut être parfaitement lisible et bien structuré : il échoue pourtant à une règle de calcul, car 20 % de 1 000 € font 200 €.

## Les contrôles successifs d'une facture

![Schéma. En haut, le modèle EN 16931 : les informations de la facture avec leurs identifiants, par exemple BT-1 pour le numéro, BT-112 pour le total toutes taxes comprises, BG-4 pour le vendeur, et ses règles, comme total toutes taxes comprises égal au total hors taxes augmenté de la TVA. Le modèle est traduit en UBL ou en CII, que contient aussi Factur-X. Le fichier passe ensuite cinq contrôles dans l'ordre : 1, le fichier est lisible ; 2, sa structure respecte le format ; 3, les règles de la norme sont respectées ; 4, les règles françaises aussi ; 5, la plateforme peut l'acheminer. Un échec à l'étape 3 ou 4 signifie que le fichier est lisible et bien construit, mais que ses informations sont fausses.](assets/img/blog/en16931-modele-controles.svg)

Une facture électronique franchit plusieurs contrôles, du plus simple au plus fin :

1. **Le fichier est lisible** : il est correctement écrit, sans balise oubliée ni caractère abîmé.
2. **Sa structure respecte le format** : chaque format a une description officielle de ses balises, de leur ordre et du type de leur contenu (une date, un montant, un code). On parle de **schéma** du format.
3. **Les règles de la norme sont respectées** : présence, calculs, codes, cohérence.
4. **Les règles françaises complémentaires** : les exigences propres à la réforme française, définies par ses spécifications officielles.
5. **La plateforme peut acheminer la facture** : le client est identifié dans l'annuaire, et rien n'empêche la transmission.

Les deux premiers contrôles vérifient **la forme** du fichier ; les deux suivants **le fond** des informations ; le dernier **la transmission**. Lire un message de rejet en gardant cet ordre en tête permet de savoir où chercher la cause.

## Les règles françaises complémentaires

La norme européenne est un socle commun. Chaque pays peut préciser ses exigences, tant qu'il reste compatible avec elle. En France, ces précisions figurent dans les spécifications officielles de la réforme, publiées par l'administration fiscale, et dans les normes françaises qui définissent les formats et profils retenus.

Pour un chef d'entreprise, la conséquence la plus visible est l'ajout de **quatre mentions obligatoires** : le SIREN du client, la catégorie de l'opération (biens, services ou les deux), l'option pour le paiement de la TVA d'après les débits le cas échéant, et l'adresse de livraison si elle diffère de l'adresse de facturation. Elles sont présentées dans [Facturation électronique : ce qui change pour les TPE en 2026 et 2027](blog/facturation-electronique-tpe-2026-2027/).

## Les versions de la norme

La première partie de la norme, qui décrit le modèle, a été publiée en 2017. Une nouvelle version, EN 16931-1:2026, a été adoptée en 2026 pour suivre l'évolution des échanges et des obligations de TVA en Europe.

Trois choses évoluent, chacune à son rythme :

- **la norme elle-même**, c'est-à-dire le modèle ;
- **les formats** UBL et CII, qui publient leurs propres versions ;
- **les règles de contrôle**, mises à jour pour suivre la norme et les exigences nationales.

Une validation se fait donc toujours **par rapport à une version** des règles. Un même fichier peut être accepté avec une version et refusé avec une autre. Le passage d'une version à l'autre est progressif et fixé par les autorités et les plateformes : en pratique, c'est votre plateforme agréée et l'éditeur de votre logiciel qui savent quelle version ils appliquent. Demandez-le-leur en cas de doute.

> **Limite**
>
> Cet article explique le fonctionnement de la norme ; il ne reprend volontairement ni la liste complète des termes, ni les identifiants des règles, ni les versions précises appliquées en France, qui figurent dans les documents officiels et évoluent. Les identifiants BT et BG cités servent d'exemples.

## Ce qu'une validation garantit, et ce qu'elle ne garantit pas

Un fichier qui passe tous les contrôles est **conforme à la forme et aux règles vérifiables** : il est bien écrit, il contient les informations obligatoires, ses calculs tombent juste et ses codes existent.

Une validation ne garantit pas, en revanche :

- **que la facture est juste commercialement** : un prix erroné mais cohérent passe tous les contrôles ;
- **que le bon taux de TVA a été appliqué** : les règles vérifient la cohérence entre taux, catégorie et montant, pas le traitement fiscal de l'opération, qui relève de votre expert-comptable ;
- **que le client acceptera la facture** : il peut la refuser pour un motif prévu, ou ouvrir un litige ;
- **qu'elle sera acceptée par une plateforme qui applique une autre version des règles**.

> **À retenir**
>
> La norme EN 16931 définit ce que contient une facture électronique et les règles de ses informations ; UBL et CII la traduisent en fichiers. Un fichier peut être bien écrit et pourtant refusé si ses informations enfreignent une règle. Une validation réussie vaut pour une version des règles donnée, et ne remplace ni la vérification commerciale ni le conseil fiscal.

## Sources

- [Commission européenne — Nouvelle version de la norme européenne de facturation électronique EN 16931](https://ec.europa.eu/newsroom/digital/items/930407/en)
- [impots.gouv.fr — Normes AFNOR et spécifications externes de la facturation électronique](https://www.impots.gouv.fr/factures-norme-afnor)
- [DGFiP — Foire aux questions « Je découvre la facturation électronique » (version du 1er septembre 2026), question 3.4 sur les nouvelles mentions](https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/290_facturation_electronique/faq---fe_je-decouvre-la-facturation-electronique.pdf)
