---
title: "Réduire le coût d’un site vitrine sans perdre son formulaire de contact"
slug: "site-vitrine-formulaire-contact"
description: "Votre site peut coûter moins cher sans perdre ses demandes de devis. Comparez six façons de garder le formulaire et vérifiez où arrivent vraiment les messages."
meta_description: "Comment réduire le coût d’un site vitrine sans perdre son formulaire : Apps Script, Netlify, services externes, schémas et vérifications avant migration."
date: "2026-12-06"
category: "Guide"
tags: ["Hébergement web", "Formulaire de contact", "Sites statiques"]
service:
  url: "prestations.html#hebergement"
  label: "Prestation : diagnostic d’hébergement"
contact:
  label: "Faire le point sur mon site et son formulaire"
  context: "Vous voulez alléger votre hébergement sans perdre vos demandes de contact ? Indiquez-nous où sont hébergés votre site et votre messagerie, sans envoyer de message client ni d’identifiants."
  sujet: "hebergement"
---

Vous pouvez alléger l’hébergement d’un site vitrine sans renoncer à son formulaire de contact. Un hébergement statique (qui affiche des pages déjà prêtes) peut suffire pour présenter votre activité, pendant qu’un autre service reçoit les messages. Pour le visiteur, le formulaire reste utilisable ; c’est le trajet de la demande qui change.

> **En bref**
>
> - Vous pouvez garder les champs et l’apparence de votre formulaire sans garder le serveur qui l’exécute.
> - Une notification par e-mail et une copie de la demande sont deux choses différentes.
> - Chez PPR-Solution, nous utilisons Google Apps Script. Un service de réception ou un formulaire intégré peut demander moins d’entretien.
> - Avant de résilier, testez un envoi avec un message fictif et vérifiez que le domaine et la messagerie ne dépendent pas de l’ancien contrat.

## Un formulaire, trois résultats différents

Comme pour un courrier, remplir le formulaire revient à rédiger une lettre ; le service la prend en charge, puis elle doit arriver à la bonne adresse. Voici ce qui se passe entre ces étapes.

1. **Le site affiche les champs.** Le visiteur renseigne son adresse et son message. Ces champs peuvent rester sur votre site, ou être affichés par un outil externe intégré dans la page.
2. **Un service reçoit la demande.** Il contrôle les champs, écarte les envois indésirables et accepte ou refuse la soumission. Il peut aussi la sauvegarder. Un hébergement statique seul ne fait pas ce travail.
3. **Vous recevez le message.** Le service le relaie par e-mail, le laisse dans un tableau de bord, ou le transmet à une autre application. Cette transmission automatique à une autre application s’appelle un *webhook*. Elle n’est pas obligatoire : pour quelques demandes par mois, un e-mail et un historique peuvent suffire.

![Schéma du trajet d’un message. Le visiteur remplit le formulaire sur le site. Le service de réception vérifie les champs et filtre le spam. Selon la solution, la demande peut être conservée dans un tableau de bord, transmise par e-mail ou envoyée à un autre outil.](assets/img/blog/formulaire-contact-trajet.svg)

Il faut distinguer **« le service a accepté votre demande »**, **« la demande est sauvegardée »** et **« l’e-mail est arrivé en boîte de réception »**. Un message accepté peut finir dans les indésirables ; un tableau de bord permet de le retrouver. À l’inverse, un formulaire qui ne garde rien hors de l’e-mail oblige à surveiller davantage la messagerie.

## Les solutions, selon le trajet du message

Ce panorama couvre les principales architectures et des services représentatifs. Les intégrations, la conservation et les limites varient selon les forfaits : vérifiez celles qui s’appliquent à votre compte avant de choisir.

![Schéma des emplacements possibles du formulaire et du traitement. Avec Apps Script ou un service de réception, le formulaire reste sur le site et le traitement se fait ailleurs. Avec Netlify Forms, les deux sont chez l’hébergeur. Avec Tally ou Microsoft Forms, les deux sont chez l’outil intégré. Une fonction peut recevoir à la même adresse que le site, et une automatisation peut relayer la demande vers d’autres outils.](assets/img/blog/formulaire-contact-architectures.svg)

### 1. Garder votre formulaire et confier la réception à Google Apps Script

**Votre formulaire → application web Apps Script → validation → e-mail et/ou Google Sheets, selon votre configuration.**

Le visiteur ne voit pas un Google Forms : il utilise votre formulaire habituel. C’est une petite application web, exécutée chez Google, qui reçoit les champs et décide quoi en faire. Vous pouvez envoyer une notification, écrire une ligne dans un tableau privé ou faire les deux. Ni l’historique ni la protection anti-spam ne s’ajoutent automatiquement.

**Quand nous le choisirions :** vous utilisez déjà Google Workspace, le volume est modeste et quelqu’un peut reprendre la configuration si elle casse. **Points de vigilance :** le propriétaire du déploiement et ses autorisations, l’accès depuis un navigateur sans compte Google, les quotas, le traitement des erreurs et les redirections de réponse. Si le formulaire enregistre une ligne et n’arrive pas à notifier, la demande n’est pas perdue ; c’est à vous de prévoir comment repérer cet échec.

[Applications web Apps Script](https://developers.google.com/apps-script/guides/web) · [Service de réponse et redirections](https://developers.google.com/apps-script/guides/content) · [Quotas Google](https://developers.google.com/apps-script/guides/services/quotas?hl=fr)

### 2. Garder votre formulaire et louer le « guichet » de réception

**Votre formulaire → adresse de réception dédiée chez le prestataire → contrôle → destinations configurées.**

Le formulaire garde l’apparence de votre site. Vous redirigez simplement les envois vers l’adresse fournie par le service. C’est le meilleur point de départ si vous ne voulez ni déménager votre site ni entretenir un script. Mais tous ces services ne redistribuent pas le message de la même façon.

:::table Services qui reçoivent les demandes de votre propre formulaire
| Service | Où arrive le message ? | Ce qui le distingue |
| --- | --- | --- |
| **[Formspree](https://formspree.io/)** | Boîte de réception Formspree et notifications ; autres actions selon la configuration. | Bon compromis pour garder son design et avoir un historique distinct de l’e-mail. [Envoi sans recharger la page](https://help.formspree.io/articles/building-your-form/submit-forms-with-javascript-ajax). |
| **[Basin](https://docs.usebasin.com/advanced-features/data-storage/)** | Soumissions stockées dans Basin, notifications configurables. | Utile quand vous voulez vérifier le spam, exporter ou régler la conservation. Basin ne propose pas de mode « e-mail sans stockage ». |
| **[Forminit, anciennement Getform](https://forminit.com/docs/why-forminit/)** | Boîte de réception ; règles pour notifier, transmettre à Sheets ou appeler un webhook. | À regarder pour dispatcher les demandes et gérer la validation ou les pièces jointes. Getform et Forminit ne sont pas deux produits distincts. |
| **[Formcarry](https://docs.formcarry.com/formcarry-api/forms-api)** | Tableau de bord par défaut, notifications et webhooks configurables. | Intéressant pour organiser plusieurs destinataires ou relier un outil métier sans changer le formulaire. |
| **[Formspark](https://documentation.formspark.io/)** | Soumissions accessibles depuis le service ; notifications et [webhook](https://documentation.formspark.io/integration/webhooks.html). | Option sobre quand vous cherchez surtout un point de réception et une sortie vers votre propre outil. |
| **[Static Forms](https://www.staticforms.dev/docs/forms/delivery)** | Tableau de bord et relais vers e-mail, Sheets, Slack ou webhook, selon la configuration. | Pratique si plusieurs équipes doivent recevoir la même demande par des canaux différents. |
| **[Web3Forms](https://docs.web3forms.com/getting-started/faq)** | E-mail en priorité ; webhooks en option. Le fournisseur dit ne pas stocker les soumissions. | Moins de copies persistantes annoncées côté service, mais pas de boîte de secours à y consulter. Les messages transitent tout de même par le fournisseur. |
| **[FormSubmit](https://formsubmit.co/documentation)** | Relais vers une boîte mail après activation ; récupération des soumissions via la fonction d’archive décrite dans la documentation. | Intégration minimaliste. Vérifiez le comportement de la redirection et les limites des options quand l’envoi se fait sans recharger la page. |
:::

Avant de retenir une offre, posez trois questions : **puis-je retrouver une demande dont l’e-mail n’est pas arrivé ? qui garde une copie ? que se passe-t-il si le quota est atteint ?** Un webhook vers un tableur ou un CRM est utile seulement si quelqu’un vérifie qu’il fonctionne. Une réponse positive du guichet ne prouve pas que le CRM a reçu sa copie.

### 3. Faire gérer le formulaire par l’hébergeur : Netlify Forms

**Votre site déployé chez Netlify → formulaire détecté au déploiement → tableau de bord Netlify → e-mail ou webhook si activé.**

Netlify peut reconnaître les formulaires dans les fichiers HTML qu’il publie. Il réceptionne ensuite les demandes sans que vous ayez à maintenir un serveur. Le visiteur peut rester sur votre site. Attention si le formulaire n’apparaît qu’après le chargement du JavaScript : Netlify doit tout de même pouvoir reconnaître ses champs dans les fichiers générés au déploiement. Un joli formulaire qui s’affiche n’est donc pas la preuve qu’il est enregistré chez Netlify.

La [documentation Forms de Netlify](https://docs.netlify.com/manage/forms/usage-and-billing/) indique que les soumissions sont gratuites et illimitées sur les offres à crédits ; les anciens forfaits peuvent différer. Cela ne rend pas le projet entier illimité : trafic et autres usages d’hébergement restent soumis aux règles du forfait. Sans recharge de crédits, un projet peut être [mis en pause](https://docs.netlify.com/manage/accounts-and-billing/billing/resume-paused-projects/). **Nous le choisirions pour un site déjà chez Netlify, pas pour déplacer un site qui marche si un simple guichet externe suffit.** [Configuration](https://docs.netlify.com/manage/forms/setup/) · [Notifications](https://docs.netlify.com/manage/forms/notifications/)

### 4. Confier aussi l’affichage du formulaire

**Votre page → formulaire hébergé par le prestataire, intégré ou ouvert par un lien → réponses stockées chez lui → notification ou intégration.**

Le prestataire fournit les champs **et** la réception. Dans un formulaire intégré, le navigateur affiche une page du prestataire à l’intérieur de la vôtre. C’est différent d’un formulaire dessiné par votre site qui doit lire une réponse d’un autre domaine. Le besoin de gérer le CORS est généralement évité pour l’envoi standard, mais il faut tester l’intégration sur mobile et prévoir un lien de secours si elle est bloquée.

- **[Tally](https://tally.so/help/embed-your-form)** : formulaire intégré ou hébergé, réponses dans Tally ; [notifications](https://tally.so/help/self-email-notifications) et [webhook](https://tally.so/help/webhooks) pour relayer les réponses. Bon choix si une autre personne doit pouvoir modifier les champs sans toucher au site.
- **[Google Forms](https://support.google.com/docs/answer/2839588)** : formulaire intégré ou ouvert via un lien, réponses [dans Forms ou dans un Google Sheets lié](https://support.google.com/docs/answer/139706). Vérifiez que le formulaire et ses réglages d’accès ne demandent pas une connexion à vos prospects.
- **[Fillout](https://support.fillout.com/integrations)** : le formulaire et les soumissions passent par Fillout ; les intégrations transmettent ensuite les réponses, par exemple à votre tableur ou à votre outil métier. Plus pertinent si vos questions changent selon les réponses ou si vous avez déjà un processus à alimenter.

- **[Microsoft Forms](https://support.microsoft.com/en-us/forms/send-a-form-to-get-responses)** : formulaire intégré ou partagé, réponses dans Forms puis [consultables dans Excel](https://support.microsoft.com/en-us/forms/check-and-share-your-form-results). À privilégier si votre entreprise est déjà équipée de Microsoft 365 ; contrôlez l’accès des personnes extérieures.
- **[Typeform](https://help.typeform.com/hc/en-us/articles/360029249212-Embed-your-form)** : formulaire hébergé et intégré, avec un parcours question par question ; les réponses sont consultables dans Typeform et peuvent être envoyées ailleurs par [webhook](https://help.typeform.com/hc/en-us/articles/360029573471-Webhooks). À choisir pour un questionnaire de qualification, plutôt que pour trois champs qu’on peut afficher ensemble.

Le compromis : on gagne en simplicité, mais on dépend davantage de l’outil pour l’apparence, les options d’accessibilité et la conservation des données.

### 5. Garder la main avec une fonction à la demande

**Votre formulaire → une petite fonction chez l’hébergeur → validation et anti-spam → prestataire d’envoi, boîte privée et/ou CRM.**

Une fonction à la demande s’exécute quand une demande arrive. Avec **[Cloudflare Workers ou Pages Functions](https://developers.cloudflare.com/pages/tutorials/forms/)**, elle peut être servie sous la même origine que le site, si l’hébergement et le routage le permettent. **[Vercel Functions](https://vercel.com/docs/functions)** suit le même principe, mais vérifiez le forfait : [Hobby est réservé à un usage personnel non commercial](https://vercel.com/docs/plans/hobby). On peut confier l’e-mail à un service transactionnel comme **[Resend](https://resend.com/docs/dashboard/domains/introduction)**, avec un domaine d’envoi vérifié. Resend envoie l’e-mail : ce n’est ni le formulaire ni le système d’archivage des demandes.

C’est la bonne option si vous devez appliquer des règles précises, éviter les doublons, ne transmettre certaines données qu’à une destination ou garder la confirmation sur votre site. Vous gagnez en contrôle, pas en absence de maintenance : il faut gérer les secrets côté serveur, les pannes de livraison, les quotas et la surveillance. Avec un outil comme [Turnstile](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/), le contrôle doit être vérifié par la fonction : afficher le widget seul ne protège pas la réception.

### 6. Relier le formulaire à un outil d’automatisation

**Formulaire ou service de réception → webhook Make ou n8n → règles de tri → équipe, tableur ou CRM.**

[Make](https://help.make.com/webhooks) et [n8n](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/) reçoivent un signal et déclenchent un scénario. Par exemple, une demande de devis va dans un tableau partagé et une demande de suivi est transmise à l’équipe support. Ils peuvent servir de premier récepteur, mais une URL de webhook publique ne suffit pas à valider ou protéger un formulaire. Pour une petite vitrine, nous garderions un vrai guichet de réception devant et réserverais l’automatisation à la redistribution : l’original reste récupérable même si le scénario échoue. Vérifiez aussi ce que conservent les journaux d’exécution et qui peut les lire.

**Et un lien « Écrivez-nous » ?** C’est une bonne sortie de secours. Il ouvre la messagerie du visiteur, mais il ne remplace pas un formulaire : certains visiteurs n’ont pas d’application mail configurée, et votre site ne sait pas si le message est parti.

## CORS : quand ça paraît envoyé mais qu’on ne sait pas

Cette partie s’adresse aux personnes qui gèrent l’intégration du formulaire. Si ce n’est pas votre cas, passez aux vérifications avant résiliation.

Une origine, c’est le protocole, le nom d’hôte et le port. Le site avec et sans « www » peut donc représenter deux origines. **Le CORS (partage des ressources entre origines) est une règle appliquée par le navigateur qui détermine si le site peut lire la réponse d’une autre origine.** Ce n’est pas un filtre anti-spam.

![Schéma de deux situations CORS. Si la vérification préalable est refusée, le navigateur n’envoie pas la demande. Si la demande est envoyée et que seule la lecture de la réponse est bloquée, le service a pu recevoir le message : vérifiez la destination avant de réessayer.](assets/img/blog/formulaire-contact-cors.svg)

- **Soumission HTML classique.** Le navigateur envoie les champs et affiche la réponse du service ou sa page de remerciement. Votre page n’a pas à lire la réponse en arrière-plan. Utilisez ce mode si le service le documente et qu’un changement de page convient.
- **Envoi asynchrone avec certains formats JSON ou en-têtes personnalisés.** Le navigateur peut d’abord demander au serveur, via une requête appelée *preflight*, s’il autorise l’opération. S’il ne l’autorise pas, la soumission principale n’est pas envoyée.
- **Envoi asynchrone au format d’un formulaire classique.** Si le service accepte ce format, l’envoi peut éviter ce contrôle préalable. Mais la demande peut être traitée alors que le navigateur ne vous laisse pas lire la réponse. C’est possible notamment si l’envoi aboutit à une redirection dont la réponse n’autorise pas votre origine. Renvoyer sans vérifier peut créer deux demandes.
- **Mode « no-cors ».** La réponse est opaque : la page ne voit ni son statut ni son contenu. N’affichez pas « Message envoyé » sur cette seule base. Ce n’est pas un contournement fiable : c’est perdre la possibilité de confirmer l’acceptation.

Pour garder une confirmation dans la page, choisissez un service qui documente la lecture de ses réponses depuis votre site, ou placez une vraie fonction de réception sur la même origine et faites-la communiquer avec le prestataire côté serveur. Si vous voulez **simuler un envoi**, faites-le sur un formulaire de recette avec une demande fictive et une boîte de test. Utilisez un vrai navigateur, notez si la requête principale est partie et suivez le même message jusqu’à sa destination. Tester le point de réception avec un outil hors navigateur ne reproduit pas le contrôle CORS. [Explications MDN](https://developer.mozilla.org/fr/docs/Web/HTTP/Guides/CORS) · [Erreurs courantes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors)

## Ce que vous pouvez vérifier avant de résilier l’ancien hébergement

- **Comparez le coût complet.** Exemple fictif : un hébergement à 12 € par mois représente 144 € par an. Si une offre statique adaptée suffit et que la réception coûte 36 € par an, l’écart est de 108 € par an *avant coût de migration*, à domaine et messagerie inchangés. Vérifiez aussi l’usage commercial autorisé : par exemple, les [règles de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) excluent certains usages commerciaux. Ne supposez pas que « gratuit » signifie « adapté à mon activité ».
- **Distinguez le site, le domaine et la messagerie.** Si votre ancien contrat héberge aussi les e-mails ou gère la zone DNS, ne le résiliez pas avant d’avoir sécurisé ces services. Vérifiez la réception du courrier du domaine séparément du formulaire.
- **Ne demandez que l’essentiel.** Adresse de réponse et message suffisent souvent. Évitez les documents sensibles au premier contact. Indiquez à quoi servent les données et vérifiez les destinataires, la conservation, la suppression, l’export et les conditions du prestataire. Évitez de multiplier les copies par défaut. [Guide CNIL pour les sites web](https://www.cnil.fr/fr/rgpd-en-pratique-communiquer-en-ligne)
- **Vérifiez le vrai parcours.** Depuis le domaine final, testez en navigation privée et sur mobile : demande valide identifiable, adresse invalide, double clic, formulaire indisponible. Retrouvez la demande dans la boîte ou le tableau prévu, vérifiez l’anti-spam, puis cliquez sur « Répondre » pour confirmer que la réponse ira au visiteur, avec un expéditeur qui reste le vôtre ou celui du prestataire.
- **Gardez les accès récupérables.** Hébergement, service de formulaire et boîte de réception doivent rester accessibles à l’entreprise. Notez qui reçoit, où retrouver un message et quoi faire si les notifications s’arrêtent. Un contrôle périodique avec un message fictif est plus utile qu’une page qui affiche toujours « Merci ».

> **À retenir**
>
> si la priorité est de garder le design actuel, nous privilégierions un guichet externe avec une boîte de réception consultable. Si l’équipe fonctionne déjà dans Google et peut reprendre le déploiement, Apps Script reste une bonne option. Si le formulaire doit être éditable par quelqu’un qui ne touche pas au site, nous choisirions un formulaire hébergé. Et nous ne ferions le passage en statique qu’après avoir reçu une demande de test du début à la fin.

## Sources

Les documentations des services sont liées dans le comparatif. Pour retrouver les références générales :

- [Google : fonctionnement et limites des applications web Apps Script](https://developers.google.com/apps-script/guides/web), [quotas](https://developers.google.com/apps-script/guides/services/quotas?hl=fr).
- [Netlify : détection des formulaires à la publication](https://docs.netlify.com/manage/forms/setup/) et [facturation des formulaires](https://docs.netlify.com/manage/forms/usage-and-billing/).
- [MDN : comment le navigateur applique le partage entre origines](https://developer.mozilla.org/fr/docs/Web/HTTP/Guides/CORS).
- [CNIL : bonnes pratiques pour un site qui collecte des coordonnées](https://www.cnil.fr/fr/rgpd-en-pratique-communiquer-en-ligne).
