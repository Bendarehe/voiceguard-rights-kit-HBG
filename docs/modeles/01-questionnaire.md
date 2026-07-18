# Diagnostic client — 30 minutes

Ce questionnaire vise une sortie précise : **une carte de risque, les inconnues bloquantes et la prochaine décision**. Il ne cherche pas à tout documenter pendant l'entretien.

## 0–5 min · Usage et population

- Qui appelle : professionnels, consommateurs, salariés, patients, mineurs ou population mixte ?
- Quelles demandes représentent 80 % des appels ?
- Quelles actions modifient une commande, un contrat, un paiement ou un dossier ?
- Qu'est-ce que l'agent peut exécuter sans validation humaine ?

**Sortie** : trois parcours prioritaires et la liste des actions à effet significatif.

## 5–12 min · Artefacts de données

Pour chaque élément, préciser `créé ?`, `stocké où ?`, `durée ?`, `qui y accède ?`, `usage secondaire ?`.

| Artefact | Créé | Stockage / région | Durée | Usage |
|---|---|---|---|---|
| Audio | | | | |
| Transcription | | | | |
| Résumé | | | | |
| Logs techniques | | | | |
| Ticket / CRM | | | | |

**Sortie** : artefacts réellement nécessaires et inconnues de conservation.

## 12–20 min · Chaîne technique

| Composant | Fournisseur | Région | Données reçues | Réutilisation / entraînement | Contrat vérifié |
|---|---|---|---|---|---|
| Téléphonie | | | | | |
| Plateforme vocale | | | | | |
| STT | | | | | |
| LLM | | | | | |
| TTS | | | | | |
| CRM / ERP | | | | | |
| E-mail / ticketing | | | | | |

**Sortie** : chaîne de sous-traitance et composants encore « à confirmer ».

## 20–26 min · Droits et reprise

- Comment l'appelant apprend-il qu'il parle à une IA ?
- Où trouve-t-il l'information complète sur les données ?
- Que se passe-t-il s'il dit « supprimez », « je conteste » ou « je veux un humain » ?
- Quel service reçoit chaque demande, sous quel délai interne et avec quelle preuve ?
- Quel niveau d'identité est exigé avant une divulgation ou une modification ?
- Quel chemin reste disponible si le webhook, le CRM ou le modèle tombe en panne ?

**Sortie** : files de reprise, SLA, canal de confirmation et fallback.

## 26–30 min · Décision immédiate

Classer chaque constat :

- **Rouge** : mise en production impossible sur cette fonctionnalité ;
- **Ambre** : pilote possible avec mesure compensatoire testée ;
- **Vert** : contrôle présent et preuve disponible ;
- **Inconnu** : information manquante, propriétaire nommé, date de réponse fixée.

## Red flags à relever sans attendre

- « On ne sait pas exactement ce que garde le fournisseur. »
- « Le prompt dit au modèle de respecter le RGPD. »
- « Si le webhook tombe, l'appel continue normalement. »
- « Le numéro affiché suffit pour identifier le client. »
- « Le bot peut rembourser les petits montants. »
- « Nous gardons les transcriptions au cas où. »

## Compte rendu de sortie

```text
Périmètre étudié :
Trois parcours prioritaires :
Actions significatives accessibles au bot :
Trois risques majeurs :
Inconnues bloquantes :
Propriétaires et échéances :
Décision suivante : atelier / audit / test / No-Go
```

[Passer au cadrage détaillé](../audit/01-cadrage.md){ .md-button .md-button--primary }
