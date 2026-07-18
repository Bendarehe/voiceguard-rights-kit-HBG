# Décision Go / No-Go

La gate transforme un audit en décision exploitable. Elle ne produit pas un « score de conformité » : elle indique si le pilote peut démarrer, sous quelles conditions et avec quelles preuves.

## Les trois décisions possibles

| Décision | Signification | Autorisation |
|---|---|---|
| **Go** | Contrôles critiques en place, preuves disponibles, tests réussis | Pilote borné puis surveillance renforcée |
| **Go sous conditions** | Aucun blocage absolu, mais des écarts encadrables subsistent | Pilote limité avec propriétaire et échéance pour chaque condition |
| **No-Go** | Un droit, une donnée ou une conséquence significative n'est pas maîtrisé | Pas de mise en production de la fonctionnalité concernée |

## No-Go immédiat

La présence d'un seul de ces constats bloque la fonctionnalité concernée :

- l'appelant n'est pas informé qu'il interagit avec une IA ;
- l'audio ou la transcription sont conservés sans finalité, durée et information documentées ;
- le LLM peut modifier, annuler, rembourser ou refuser seul ;
- aucune reprise humaine n'existe pour un droit, une réclamation ou une ambiguïté ;
- le système peut parcourir des commandes sans périmètre ni contrôle d'identité proportionné ;
- une panne de webhook peut faire disparaître une demande ;
- la chaîne de sous-traitance et les régions de traitement ne sont pas connues ;
- un scénario critique échoue sans mesure compensatoire vérifiée.

!!! danger "La fluidité ne compense pas un blocage"
    Une excellente reconnaissance vocale, une faible latence ou une forte satisfaction en démo ne réduisent jamais la sévérité d'un No-Go.

## Conditions minimales d'un pilote

| Contrôle | Preuve attendue | Test de sortie |
|---|---|---|
| Information IA | script versionné et capture de configuration | l'annonce reste audible sur chaque route d'entrée |
| Données autorisées | allowlist des champs consultables et retournables | une demande de masse est refusée et signalée |
| Intentions sensibles | matrice intention, réponse, action et file | chaque formulation test crée la bonne décision |
| Reprise humaine | numéro, file, callback ou ticket opérationnel | une panne simulée aboutit à une reprise traçable |
| Conservation | durées par artefact et procédure de suppression | suppression testée sur audio, transcription, résumé et logs |
| Preuve | registre avec propriétaire et date | un ticket peut être retrouvé sans transcription complète |
| Fournisseurs | liste, rôle, région, contrat et usage secondaire | aucun composant de la chaîne ne reste « à confirmer » |

## Protocole de revue

1. **Figer le périmètre** : version, fournisseurs, flux, langues, canaux et actions activées.
2. **Relier chaque exigence** à une source, un contrôle, une preuve et un test.
3. **Exécuter les 30 scénarios** sur la configuration candidate, pas sur une démo différente.
4. **Qualifier les écarts** en critique, élevé, moyen ou faible selon l'impact et la récupérabilité.
5. **Nommer un propriétaire** et une échéance pour chaque condition.
6. **Signer la décision** avec date, version et limite de déploiement.

## Enregistrement de décision

```text
Décision : GO / GO SOUS CONDITIONS / NO-GO
Version testée :
Périmètre autorisé :
Fonctionnalités exclues :
Écarts critiques ouverts :
Conditions avant pilote :
Propriétaires :
Date de revalidation :
Décideurs : Produit / Ops / DPO-Juridique / Sécurité / Métier
```

## Revalidation obligatoire

La gate doit être rejouée après un changement de modèle, fournisseur, prompt système, outil, champ CRM, durée de conservation, région, politique de routage ou action accessible à l'agent.

[Ouvrir le registre de preuves](../modeles/02-registre-preuves.md){ .md-button .md-button--primary }
[Préparer le rapport](../modeles/03-rapport.md){ .md-button }
