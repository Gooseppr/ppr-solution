---
title: "Domaine, DNS, hébergement : qui fait quoi pour votre site ?"
slug: "domaine-hebergement-difference"
description: "Le nom de domaine, le DNS et l'hébergement sont trois choses différentes, parfois chez trois prestataires. Les distinguer permet de savoir où chercher quand le site ne répond plus."
meta_description: "Comprendre la différence entre nom de domaine, DNS et hébergement web, et savoir à qui s'adresser quand votre site ou vos emails ne fonctionnent plus."
date: "2026-10-28"
updated: "2026-11-02"
category: "Formation"
tags: ["Domaine", "DNS", "Hébergement"]
service:
  url: "prestations.html#dns"
  label: "Prestation : domaine et DNS"
contact:
  label: "Situer mon problème avec vous"
  context: "Votre site ou vos emails ont cessé de fonctionner et vous ne savez pas quel prestataire contacter ? Décrivez ce que vous constatez, nous vous aidons à situer le problème."
  sujet: "dns"
---

Quand un site ne s'affiche plus, la première question est souvent : « à qui dois-je m'adresser ? ». Pour y répondre, il faut distinguer trois éléments qui travaillent ensemble mais qui peuvent être gérés par des prestataires différents : le nom de domaine, le DNS et l'hébergement.

> **En bref**
>
> - Le nom de domaine est votre adresse (`votre-site.fr`) ; il se loue et doit être renouvelé.
> - Le DNS est l'annuaire qui relie cette adresse à vos serveurs (site et emails).
> - L'hébergement est l'ordinateur qui stocke et fait fonctionner votre site.
> - Ces trois éléments peuvent être chez trois prestataires différents : savoir où est chacun accélère tout dépannage.

## Le nom de domaine : votre adresse

Le nom de domaine, c'est `votre-site.fr`. Il ne contient ni pages, ni fichiers : c'est un droit d'usage d'une adresse, loué pour une durée déterminée (souvent un an) auprès d'un **registraire**.

> **Définition : registraire**
>
> L'entreprise auprès de laquelle vous louez votre nom de domaine (par exemple votre hébergeur, ou un prestataire spécialisé). C'est elle qui vous rappelle la date de renouvellement.

S'il n'est pas renouvelé, il expire, et le site comme les emails associés cessent de fonctionner.

## Le DNS : l'annuaire

Le DNS (pour *Domain Name System*, « système de noms de domaine ») fait le lien entre le nom de domaine et les serveurs. Il fonctionne comme un annuaire : il contient des **enregistrements**, c'est-à-dire des lignes qui indiquent, par exemple :

- où se trouve le site (enregistrements `A` ou `CNAME`) ;
- quel serveur reçoit les emails (enregistrements `MX`) ;
- des informations de vérification ou de sécurité (enregistrements `TXT`).

Concrètement, avant d'afficher la moindre page, le navigateur doit traduire `votre-site.fr` en adresse de serveur. Il ne consulte pas directement votre prestataire DNS : il passe par un **résolveur**, un service de recherche fourni par votre fournisseur d'accès à Internet, qui remonte l'annuaire à sa place.

:::schema assets/img/blog/resolution-dns.svg
1. Le navigateur demande l'adresse de `votre-site.fr` au résolveur DNS de votre fournisseur d'accès.
2. Le résolveur interroge les serveurs racine, puis le registre du `.fr`, qui lui indiquent quel serveur DNS gère votre domaine.
3. Ce serveur DNS, chez votre prestataire, répond avec l'adresse de l'hébergement : `203.0.113.10`.
4. Le résolveur transmet la réponse au navigateur et la garde en mémoire pendant une durée fixée dans l'enregistrement.
5. Le navigateur se connecte à l'hébergement à cette adresse.
:::

Cette mise en mémoire (le « cache ») évite de refaire tout le trajet à chaque visite. C'est aussi elle qui explique le délai de propagation décrit plus bas.

Une erreur ou un oubli dans ces enregistrements, typiquement lors d'un changement d'hébergeur, suffit à rendre le site ou la messagerie injoignable. Après une modification, la prise en compte n'est pas immédiate partout.

> **Définition : propagation**
>
> Le délai pendant lequel les ordinateurs du monde entier mettent à jour leur copie de l'annuaire DNS. Il va de quelques minutes à 48 heures ; pendant ce temps, certains visiteurs voient encore l'ancienne version.

## L'hébergement : là où vit le site

L'hébergement, c'est le serveur qui stocke les fichiers du site, exécute PHP et interroge la base de données. C'est aussi là qu'est installé le certificat HTTPS, l'équivalent d'une pièce d'identité numérique du site : il permet au navigateur d'afficher le cadenas et de chiffrer les échanges avec vos visiteurs.

## Trois prestataires, ou un seul

Beaucoup d'hébergeurs proposent les trois services ensemble, mais ce n'est pas obligatoire. Il est fréquent que le domaine ait été acheté chez un prestataire, que le DNS soit géré ailleurs et que le site soit hébergé chez un troisième. C'est souvent ce qui complique les dépannages.

:::table Où chercher selon le symptôme
| Ce que vous constatez | Piste la plus probable |
| --- | --- |
| **Le site et les emails tombent en même temps** | Domaine expiré ou DNS modifié |
| **Le site s'affiche chez certains, pas chez d'autres** | Changement DNS récent, en cours de propagation |
| **Erreur 500 ou page blanche** | Hébergement : configuration, PHP ou fichiers |
| **« Votre connexion n'est pas privée »** | Certificat HTTPS sur l'hébergement |
| **Les emails n'arrivent plus, le site fonctionne** | Enregistrements MX du DNS |
:::

> **À retenir**
>
> Avant toute intervention, notez où sont gérés votre domaine, votre DNS et votre hébergement, ainsi que les accès correspondants. Cette simple liste fait gagner beaucoup de temps le jour où un problème survient.

## Sources

- [RFC 1034 : concepts et fonctionnement du DNS](https://www.rfc-editor.org/rfc/rfc1034) (IETF).
- [RFC 1035 : enregistrements et format des messages DNS](https://www.rfc-editor.org/rfc/rfc1035) (IETF).
- [Les serveurs racine du DNS](https://www.iana.org/domains/root/servers) (IANA).
- [Afnic](https://www.afnic.fr/), registre des noms de domaine en `.fr`.
