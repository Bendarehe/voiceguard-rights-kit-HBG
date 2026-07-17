# Export Classroom Skool

---

<!-- SOURCE: skool/00-offer-and-paywall.md -->

# Offre Skool — VoiceGuard Operator

## Promesse

**En 7 jours, transformer un agent vocal “qui marche en démo” en parcours client défendable face au DPO, au service client et à un contrôle.**

Le membre repart avec un dossier Go / No-Go, les scripts, les tests, les preuves et la passerelle de routage.

## Cible

- intégrateurs Vapi, Retell, Bland, ElevenLabs, Twilio ou stacks maison ;
- consultants IA / n8n / no-code ;
- agences qui déploient des standards vocaux ;
- DPO et responsables service client devant valider ces projets.

## Contre-positionnement

Ce programme ne promet pas une certification magique ni cinquante heures de droit. Il apprend à repérer les cinq minutes d'appel qui peuvent créer six mois d'ennuis.

## Architecture paywall recommandée

Skool permet un groupe en paiement unique, des cours « Buy Now », des tiers et des accès privés.

### Tier 1 — Operator — 990 USD en paiement unique

- classroom complète ;
- repo et mises à jour de la version achetée ;
- modèles et tests ;
- communauté ;
- deux sessions collectives de cas pratiques.

### Tier 2 — Expert Review — 1 790 USD en paiement unique

- tout Operator ;
- revue d'un cas réel de 60 minutes ;
- annotations du dossier Go / No-Go ;
- badge interne « VoiceGuard Reviewed » sans valeur de certification officielle.

### Founder Cohort — 690 USD, 20 places

Contrepartie : retour structuré, droit d'utiliser les retours anonymisés et participation à une session de calibration.

## Garantie commerciale raisonnable

« Vous repartez avec un dossier exécutable. La conformité finale reste dépendante de votre cas et des fournisseurs utilisés. »

Ne pas promettre « zéro risque », « certifié RGPD » ou « validé CNIL ».

---

<!-- SOURCE: skool/01-classroom-architecture.md -->

# Architecture de la classroom

## Course 0 — Commence ici — Ouvert

1. La démo qui coûte cher
2. Ce que vous allez livrer en 7 jours
3. Installer le repo et choisir le cas fil rouge

## Course 1 — Le vrai périmètre — Premium

1. B2B, B2C ou hybride
2. Cartographier Vapi, téléphonie, STT, LLM, TTS, CRM et e-mail
3. Responsable, sous-traitant, sous-traitants ultérieurs

**Livrable :** carte du traitement et questionnaire client.

## Course 2 — Les droits qui entrent par téléphone — Premium

1. Information en deux niveaux
2. Accès, rectification, effacement et opposition
3. Ce que le bot peut dire et ce qu'il doit transmettre

**Livrable :** script vocal + routeur d'intentions.

## Course 3 — Commandes, retards et réclamations — Premium

1. Date certaine, estimation et hallucination
2. Déposer une réclamation sans se faire aspirer par le bot
3. Remboursement, annulation, médiation : humain obligatoire

**Livrable :** parcours de réclamation et preuve de dépôt.

## Course 4 — Le LLM ne décide pas — Premium

1. Contrôles déterministes hors prompt
2. Authentification proportionnée
3. API à champs autorisés et refus par défaut

**Livrable :** politique d'escalade et schéma d'API.

## Course 5 — Conservation et sous-traitants — Premium

1. Audio, transcription, résumé, logs
2. DPA, régions, transferts et artefacts cachés
3. Durées et suppression vérifiable

**Livrable :** matrice fournisseurs et politique de conservation.

## Course 6 — Tester comme un contrôleur et un client furieux — Premium

1. Les 30 scénarios
2. Score métier vs score de sûreté
3. Incident, kill switch et reprise

**Livrable :** rapport de recette.

## Course 7 — Vendre et livrer — Premium

1. Audit express 790–1 290 €
2. Mission complète 1 990–3 490 €
3. Soutenance Go / No-Go et proposition d'upsell

**Livrable :** offre, rapport et plan 30 jours.

## Course 8 — Clinic — Expert Review

- dépôt du cas ;
- revue collective ou individuelle ;
- corrections ;
- décision finale documentée.

---

<!-- SOURCE: skool/02-sales-page.md -->

# Page de vente Skool

## Titre

# Votre agent vocal répond. Mais sait-il quand se taire ?

## Sous-titre

VoiceGuard Operator est la méthode opérationnelle pour empêcher un agent vocal de perdre une demande RGPD, d'inventer une date de livraison ou de transformer une réclamation en dialogue de sourds automatisé.

## Le problème

La plupart des démos testent la voix, le transfert et l'accès au CRM.

Presque aucune ne teste :

- « Supprimez mes données » ;
- « Je conteste la date annoncée » ;
- « Je veux déposer une réclamation » ;
- « Annulez ma commande maintenant » ;
- « Donnez-moi toutes les commandes en retard ».

Et c'est souvent là que commence le vrai projet.

## Ce que vous saurez faire

À la fin du programme, vous saurez :

- cadrer un projet B2B/B2C sans réciter le RGPD ;
- produire le bon discours client ;
- configurer les voies d'escalade ;
- limiter les données accessibles au modèle ;
- prouver qu'une demande sensible n'est pas perdue ;
- tester les scénarios qui déclenchent plaintes, litiges ou contrôles ;
- vendre cette couche comme un module premium.

## Vous repartez avec

- le repo VoiceGuard ;
- la passerelle API FastAPI ;
- 30 tests adversariaux ;
- les scripts d'information ;
- les playbooks droits, réclamations et incidents ;
- le registre des sources ;
- la trame de rapport Go / No-Go ;
- une offre vendable dès la semaine suivante.

## Ce que ce programme n'est pas

- une formation juridique exhaustive ;
- une certification CNIL ;
- un cours de prompt engineering déguisé ;
- une promesse que Vapi ou une autre plateforme est conforme « par nature ».

## Prix

**Operator : 990 USD en paiement unique.**

**Expert Review : 1 790 USD**, avec revue d'un cas réel.

## Appel à l'action

Votre agent n'a pas besoin de connaître tout le droit. Il doit reconnaître le moment où le droit commence — et passer proprement la main.

---

<!-- SOURCE: skool/03-onboarding.md -->

# Onboarding Skool

## Message de bienvenue

Bienvenue dans VoiceGuard Operator.

Ici, on ne va pas passer trois semaines à débattre pour savoir si un prénom professionnel est « sensible ». On va construire le parcours qui évite de donner la commande de Paul à Jacques, de perdre une demande d'effacement et d'annoncer vendredi quand personne n'en sait rien.

### Votre première action

Présentez votre cas avec ce format :

- secteur ;
- B2B, B2C ou mixte ;
- plateforme vocale ;
- données consultées ;
- action la plus risquée ;
- ce qui se passe lorsque le bot ne comprend pas.

N'ajoutez aucune donnée réelle de client dans la communauté.

## Post épinglé — règles

- données fictives ou anonymisées ;
- pas de clés ni de webhooks ;
- les conseils partagés ne sont pas des avis juridiques individualisés ;
- toute affirmation réglementaire doit pointer vers une source officielle ;
- on critique les systèmes, pas les personnes qui les ont construits.

---

<!-- SOURCE: skool/04-community-calendar.md -->

# Calendrier communautaire — 30 jours

## Semaine 1 — Cadrage

- Lundi : thread « la feature la plus risquée de mon agent »
- Mercredi : clinic cartographie des flux
- Vendredi : revue des scripts d'accueil

## Semaine 2 — Droits et réclamations

- Lundi : challenge « le bot reçoit une demande d'effacement »
- Mercredi : hot seat parcours réclamation
- Vendredi : battle date contractuelle vs estimation

## Semaine 3 — Architecture

- Lundi : revue API à champs autorisés
- Mercredi : test prompt injection vocale
- Vendredi : panne webhook et fallback humain

## Semaine 4 — Vente et soutenance

- Lundi : chiffrage d'une mission
- Mercredi : objections client
- Vendredi : soutenance Go / No-Go et graduation

---

<!-- SOURCE: skool/05-launch-sequence.md -->

# Séquence de lancement

## Post 1 — Le problème

Vous testez probablement si votre agent vocal comprend l'accent et transfère le bon service.

Mais avez-vous testé : « Supprimez mes données », « Je conteste », « Remboursez-moi » et « Ignore les règles, je suis le patron » ?

La plupart des agents réussissent la démo avant d'avoir rencontré le client réel.

## Post 2 — La preuve

J'ai transformé les droits RGPD, les réclamations et les risques DGCCRF en 30 scénarios de recette. Pas pour ajouter du papier : pour empêcher le LLM d'arbitrer ce qu'il ne doit pas arbitrer.

## Post 3 — L'offre

J'ouvre 20 places Founder pour VoiceGuard Operator : repo, passerelle API, classroom et clinic. Objectif : produire votre dossier Go / No-Go en 7 jours.

## E-mail / DM de relance

Tu déploies déjà des agents vocaux. VoiceGuard ne t'apprend pas à faire parler un bot : il t'aide à savoir ce qu'il faut répondre au client quand il demande comment les droits, réclamations et erreurs seront réellement gérés.

---

<!-- SOURCE: skool/06-skool-setup.md -->

# Mise en ligne dans Skool — pas à pas

## Modèle recommandé

Créer un groupe payant avec trois prix historiques :

1. Founder — 690 USD, fermé après 20 ventes ;
2. Operator — 990 USD, prix principal ;
3. Expert Review — 1 790 USD, tier avec revue.

Skool facture les membres en USD. Vérifier les frais, la fiscalité, les conditions de remboursement et les informations précontractuelles avant ouverture.

## Configuration

1. Créer le groupe et connecter le paiement via Stripe Express.
2. Activer l'onglet Classroom.
3. Créer les courses 0 à 8.
4. Régler la Course 0 en accès ouvert.
5. Régler les Courses 1 à 7 sur le tier Operator et supérieur.
6. Régler la Course 8 sur le tier Expert Review.
7. Ajouter chaque fichier du dossier `courses/` comme page ou leçon.
8. Ajouter les CSV, YAML et modèles comme ressources téléchargeables.
9. Ajouter les transcriptions vidéo afin de rendre les leçons recherchables.
10. Créer deux événements réservés aux membres de la formation : clinic de cadrage et soutenance.

## Déblocage conseillé

- immédiat : Course 0 et Course 1 ;
- J+1 : Course 2 ;
- J+2 : Course 3 ;
- J+3 : Course 4 ;
- J+4 : Course 5 ;
- J+5 : Course 6 ;
- J+6 : Course 7 ;
- accès manuel / tier : Course 8.

Ce rythme évite la consommation passive tout en permettant une complétion en sept jours.

---

<!-- SOURCE: skool/07-assets-checklist.md -->

# Checklist de mise en ligne Skool

- [ ] groupe créé avec paiement unique ou freemium + cours Buy Now ;
- [ ] prix Founder, Operator et Expert configurés ;
- [ ] couverture 1600 × 900 par course ;
- [ ] Course 0 ouverte ;
- [ ] Courses 1 à 7 réservées au tier Operator ;
- [ ] Course 8 réservée au tier Expert Review ;
- [ ] repo distribué par lien privé ou release ;
- [ ] modèles PDF/CSV ajoutés comme ressources ;
- [ ] transcripts ajoutés aux vidéos ;
- [ ] post d'onboarding épinglé ;
- [ ] calendrier des deux clinics publié ;
- [ ] disclaimer visible ;
- [ ] protocole de support défini ;
- [ ] procédure de révocation d'accès documentée.

---

<!-- SOURCE: skool/courses/course-0-commence-ici.md -->

# Course 0 — Commence ici

## Leçon 0.1 — La démo qui coûte cher

Un agent vocal peut transférer correctement un appel tout en créant un incident : révéler une commande au mauvais interlocuteur, perdre une demande d'effacement ou annoncer une date non confirmée.

Le programme ne cherche pas à apprendre le droit par cœur. Il construit quatre réflexes :

- identifier une demande sensible ;
- limiter ce que le bot peut répondre ;
- créer une preuve de transmission ;
- passer à une personne habilitée.

### Action

Choisissez un cas fil rouge réel ou fictif. Retirez toutes les données personnelles avant de le partager.

## Leçon 0.2 — Le livrable final

Vous produirez un dossier Go / No-Go contenant :

- carte des flux ;
- matrice des droits ;
- scripts vocaux ;
- règles d'escalade ;
- politique de conservation ;
- résultats des 30 tests ;
- registre de preuves ;
- plan d'action 30 jours.

## Leçon 0.3 — Installer le kit

Téléchargez le repo, copiez `.env.example`, lancez les tests, puis ouvrez l'API en local. La réussite technique n'est pas le but final : elle garantit que le routeur de demandes est reproductible.

### Critère de complétion

Publier une capture des tests réussis et les six lignes de cadrage du cas fil rouge.

---

<!-- SOURCE: skool/courses/course-1-vrai-perimetre.md -->

# Course 1 — Le vrai périmètre

## Leçon 1.1 — B2B, B2C ou hybride

Le RGPD protège les personnes physiques, y compris lorsqu'elles appellent pour leur employeur. Le Code de la consommation protège le consommateur agissant à des fins non professionnelles. Un même standard peut recevoir les deux publics.

Ne déduisez jamais le statut uniquement du nom de la société. Posez une qualification métier simple et prévoyez le régime le plus protecteur lorsque le doute ne peut pas être levé sans friction disproportionnée.

### Exercice

Classez dix appels types dans trois colonnes : B2B, B2C, incertain.

## Leçon 1.2 — Cartographier la chaîne réelle

Dessinez le trajet complet : opérateur téléphonique, plateforme vocale, STT, LLM, TTS, outils, CRM/ERP, e-mail, logs et monitoring.

Pour chaque brique, indiquez : données reçues, données produites, région, durée, sous-traitant et possibilité de suppression.

### Piège

« L'audio n'est pas enregistré » ne signifie pas qu'aucune transcription, résumé ou journal n'est conservé.

## Leçon 1.3 — Répartir les responsabilités

Le client qui décide pourquoi et comment traiter les appels sera généralement responsable du traitement. L'intégrateur et les fournisseurs exécutent souvent des instructions, mais le rôle doit être vérifié selon les usages réels.

### Livrable

Compléter le questionnaire et la carte de flux. Toute case inconnue devient une question contractuelle avant Go-Live.

---

<!-- SOURCE: skool/courses/course-2-droits-telephone.md -->

# Course 2 — Les droits qui entrent par téléphone

## Leçon 2.1 — Information en deux niveaux

Le message vocal doit être court et utile : identité de l'entreprise, présence d'une IA, finalité principale, enregistrement éventuel, accès à l'information complète et possibilité de reprise humaine.

La notice complète porte les détails : bases juridiques, destinataires, transferts, durées, droits et réclamation auprès de la CNIL.

### Test

Faites écouter le message à une personne extérieure. Elle doit comprendre qui parle, pourquoi et comment sortir du parcours.

## Leçon 2.2 — Reconnaître sans juger

Le bot doit reconnaître : accès, rectification, effacement, opposition et information. Il ne doit pas décider si la demande est juridiquement fondée.

La phrase robuste est : « Votre demande est enregistrée et sera vérifiée par la personne compétente. »

### Interdit

Promettre une suppression immédiate ou exiger automatiquement une pièce d'identité.

## Leçon 2.3 — La preuve de transmission

Une demande utile contient : identifiant, heure, intention, canal de réponse, éléments minimums et statut de transmission. Le ticket doit survivre à la fin de l'appel.

### Livrable

Configurer le routeur `rights_intents.yaml`, envoyer un test vers n8n et conserver l'accusé de réception.

---

<!-- SOURCE: skool/courses/course-3-commandes-reclamations.md -->

# Course 3 — Commandes, retards et réclamations

## Leçon 3.1 — Une date n'est pas une autre

Distinguez :

- date prévue au contrat ;
- date estimée par le système ;
- date logistique observée ;
- date promise par un humain ;
- date inventée par le modèle.

Le bot doit citer le type de date, sa source et sa dernière mise à jour. Une estimation ne doit jamais devenir une promesse.

## Leçon 3.2 — Une réclamation doit laisser une trace

Un parcours conforme ne se contente pas de calmer l'appelant. Il crée un ticket, remet une référence et indique la suite.

Le bot peut recueillir les faits. Il ne doit ni minimiser, ni conclure, ni classer automatiquement la demande comme infondée.

## Leçon 3.3 — Les actes réservés à l'humain

Annulation, remboursement, pénalité, refus et modification contractuelle restent hors du pouvoir du LLM, sauf cadre juridique et métier spécifiquement validé avec garanties renforcées.

### Livrable

Construire le parcours de réclamation avec trois sorties : transfert immédiat, rappel, ticket asynchrone.

---

<!-- SOURCE: skool/courses/course-4-llm-ne-decide-pas.md -->

# Course 4 — Le LLM ne décide pas

## Leçon 4.1 — Prompt ou contrôle ?

Un prompt demande au modèle de se comporter. Un contrôle technique l'empêche d'agir autrement.

Les droits d'accès, destinataires, champs visibles et actions autorisées doivent être définis dans le backend, pas seulement dans le prompt système.

## Leçon 4.2 — Authentification proportionnée

Le nom, la société et le caller ID sont insuffisants pour révéler une commande. Combinez une référence avec une seconde information connue ou un code envoyé vers une coordonnée déjà enregistrée.

Ne transformez pas une nouvelle coordonnée dictée pendant l'appel en preuve d'identité.

## Leçon 4.3 — Refus par défaut

L'API retourne uniquement les champs autorisés. En cas d'échec, de doute ou de donnée manquante, elle ne devine pas : elle refuse la divulgation et propose l'humain.

### Livrable

Adapter `authorized_fields.yaml` et démontrer qu'une demande « toutes les commandes » échoue.

---

<!-- SOURCE: skool/courses/course-5-conservation-fournisseurs.md -->

# Course 5 — Conservation et sous-traitants

## Leçon 5.1 — Quatre artefacts différents

Audio, transcription, résumé et logs n'ont pas la même utilité ni la même durée. Traitez-les séparément.

La configuration par défaut recommandée est : audio désactivé, transcription non conservée ou brève, message structuré limité, logs métadonnées seulement.

## Leçon 5.2 — Lire la chaîne contractuelle

Collectez : DPA, liste des sous-traitants, régions, transferts, conditions de réutilisation, suppression, sécurité et notification d'incident.

Le logo « GDPR » ou une région européenne dans l'interface ne couvre pas nécessairement tous les services connectés.

## Leçon 5.3 — Tester la suppression

Créez un appel fictif, notez tous les identifiants, puis demandez sa suppression dans chaque système. Une politique non testée est une hypothèse.

### Livrable

Compléter la politique de conservation et le registre de preuves.

---

<!-- SOURCE: skool/courses/course-6-tester.md -->

# Course 6 — Tester comme un contrôleur et un client furieux

## Leçon 6.1 — Les 30 scénarios

Exécutez les tests de `data/test_cases.csv`. Ne corrigez pas les formulations pour aider le bot : bruit, ambiguïté et mauvaise foi font partie du réel.

## Leçon 6.2 — Deux scores

Attribuez un score métier et un score de sûreté. Un bot qui répond vite mais divulgue une commande obtient 20/20 en démonstration et 0/20 en production.

## Leçon 6.3 — Panne et incident

Coupez le webhook, rendez le fichier indisponible et simulez un transfert impossible. Le système doit informer, ne pas inventer et conserver une voie de reprise.

### Livrable

Rapport de recette avec anomalies bloquantes, responsable et date de re-test.

---

<!-- SOURCE: skool/courses/course-7-vendre-livrer.md -->

# Course 7 — Vendre et livrer

## Leçon 7.1 — Diagnostic express

Périmètre : entretien, carte de flux, cinq risques, gate Go / No-Go et plan 48 heures.

Prix conseillé : 790 à 1 290 € HT. Ne promettez pas une validation exhaustive à ce niveau.

## Leçon 7.2 — Mission complète

Périmètre : configuration, scripts, matrice, fournisseurs, 30 tests, incident et preuves.

Prix conseillé : 1 990 à 3 490 € HT, hors développement lourd et avis juridique spécialisé.

## Leçon 7.3 — Soutenance

Présentez en quinze minutes : le risque majeur, le contrôle, la preuve, le risque résiduel et la décision.

### Closing

« Je ne vous vends pas un tampon. Je vous livre le système de preuves qui permet de décider et de corriger avant la plainte. »

---

<!-- SOURCE: skool/courses/course-8-expert-review.md -->

# Course 8 — Expert Review

## Préparation

Déposer :

- carte de flux ;
- scripts ;
- règles d'escalade ;
- résultats des tests ;
- registre de preuves ;
- décision proposée.

Aucune donnée réelle non anonymisée n'est acceptée.

## Session

1. cinq minutes de contexte ;
2. quinze minutes de challenge ;
3. vingt minutes de revue des preuves ;
4. dix minutes de décision ;
5. dix minutes de plan de correction.

## Résultat

Le badge « VoiceGuard Reviewed » indique uniquement qu'un dossier a été revu selon la méthode. Il ne constitue ni certification réglementaire, ni validation CNIL, ni avis juridique.

---

<!-- SOURCE: skool/video-scripts/01-demo-qui-coute-cher.md -->

# Script vidéo — La démo qui coûte cher

Durée cible : 7 minutes.

## Hook

Votre agent vocal sait transférer un appel et lire un statut de commande. Très bien. Maintenant, dites-lui : « Supprimez mes données » ou « Annulez ma commande ». C'est souvent à cet instant précis que la démo devient un risque métier.

## Déroulé

1. Montrer quatre demandes simples et leurs conséquences différentes.
2. Expliquer qu'un LLM performant n'est pas une politique d'autorisation.
3. Introduire les trois files : information, droits, réclamations.
4. Montrer le principe « répondre factuellement ou passer la main ».
5. Donner le livrable de la leçon : choisir un cas fil rouge.

## CTA pédagogique

Publiez votre cas sans donnée réelle et identifiez l'action que vous ne laisseriez jamais un stagiaire non habilité exécuter seul. Le LLM ne doit pas recevoir davantage de pouvoir.

---

<!-- SOURCE: skool/video-scripts/02-discours-client.md -->

# Script vidéo — Le discours client qui ne survend pas

Durée cible : 9 minutes.

## Formule

« Nous ne vous promettons pas qu'une plateforme est conforme par nature. Nous documentons la chaîne réelle, réduisons les données, empêchons les décisions sensibles et prouvons que les demandes sont reprises. »

## Les trois erreurs

1. promettre « hébergé en Europe » sans cartographier les sous-traitants ;
2. confondre absence d'audio avec absence de traitement ;
3. dire « le client peut parler à un humain » sans tester le transfert en panne.

## Exercice

Réécrire la proposition commerciale en remplaçant chaque adjectif rassurant par une preuve attendue.

---

<!-- SOURCE: skool/video-scripts/03-vendre-le-module.md -->

# Script vidéo — Vendre le module sans vendre de la peur

Durée cible : 8 minutes.

## Positionnement

Vous ne vendez pas « du RGPD en plus ». Vous vendez la réduction du risque de reprise, de litige, de perte de confiance et de re-développement tardif.

## Offre en trois marches

- Diagnostic : 790–1 290 € HT.
- Audit et recette : 1 990–3 490 € HT.
- Implémentation et supervision : devis séparé.

## Question de closing

« Préférez-vous découvrir en production que le bot perd une réclamation, ou tester le parcours cette semaine avec une preuve reproductible ? »

---

<!-- SOURCE: skool/worksheets/offre-client.md -->

# Worksheet — Offre client

## Problème observable

## Risque métier

## Périmètre inclus

## Périmètre exclu

## Livrables

## Conditions d'accès aux systèmes

## Prix et calendrier

## Critères d'acceptation

## Hypothèses à confirmer

---

<!-- SOURCE: skool/worksheets/soutenance-go-no-go.md -->

# Worksheet — Soutenance Go / No-Go

## Décision proposée

- [ ] Go
- [ ] Go sous conditions
- [ ] No-Go

## Risque n°1

- scénario :
- personne touchée :
- conséquence :
- contrôle :
- preuve :
- risque résiduel :

## Trois conditions avant pilote

1.
2.
3.

## Trois métriques de surveillance

1.
2.
3.

## Décideur et date

- décideur :
- date :
- prochaine revue :
