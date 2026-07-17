# ADR-0001: Passer par une gateway déterministe local-first

**Date**: 2026-07-17
**Status**: Accepted
**Deciders**: Propriétaire du dépôt
**Consulted**: Produit, conformité opérationnelle
**Informed**: Clients et intégrateurs

---

## Context and Problem

**Situation**:
Les agents vocaux peuvent détecter des intentions sensibles liées aux droits RGPD, aux réclamations, aux demandes contractuelles et aux incidents. Une réponse générative directe peut inventer une décision, exposer des données ou masquer le besoin de reprise humaine.

**Constraints**:
- Les données d'appel peuvent contenir de la PII et doivent rester minimisées.
- Les règles doivent être auditables par un non-développeur.
- Le kit doit fonctionner sans dépendre d'un fournisseur vocal précis.

**Success Criteria**:
- Les décisions sensibles sont déterministes et couvertes par tests.
- Les transcriptions complètes ne sont pas requises pour router une demande.
- Les erreurs de webhook basculent vers un humain sans exposer de détail technique.

---

## Options Considered

### Option A: Règles dans le prompt de l'agent vocal
**Description**:
Mettre toutes les limites dans le prompt système de l'agent.

**Pros**:
- Mise en place rapide.
- Aucun service supplémentaire.

**Cons**:
- Peu testable.
- Vulnérable aux injections et aux dérives de formulation.
- Difficile à auditer comme preuve opérationnelle.

**Implementation Cost**: faible
**Maintenance Cost**: élevé à chaque changement de prompt ou fournisseur

### Option B: Gateway déterministe local-first
**Description**:
L'agent vocal transmet une intention structurée minimale à une API qui applique des politiques déterministes.

**Pros**:
- Testable en CI.
- Minimise les données nécessaires.
- Compatible avec plusieurs orchestrateurs vocaux.

**Cons**:
- Ajoute un composant runtime.
- Nécessite une intégration webhook.

**Implementation Cost**: moyen
**Maintenance Cost**: faible à moyen

### Option C: Back-office juridique complet
**Description**:
Construire un système de case management complet.

**Pros**:
- Couverture fonctionnelle large.
- Workflow métier complet.

**Cons**:
- Dépasse le périmètre MVP.
- Risque d'over-engineering et d'obligations de stockage supplémentaires.

**Implementation Cost**: élevé
**Maintenance Cost**: élevé

---

## Decision Matrix

| Criterion (weight) | Prompt only | Gateway | Back-office |
|---|---:|---:|---:|
| Testabilité (35%) | 1 | 5 | 4 |
| Minimisation PII (25%) | 2 | 5 | 2 |
| Rapidité MVP (20%) | 5 | 4 | 1 |
| Auditabilité (20%) | 1 | 5 | 4 |
| **TOTAL** | **2.0** | **4.8** | **2.9** |

---

## Decision

**Choice**: Gateway déterministe local-first.

**Justification**:
Le kit doit empêcher l'agent vocal de décider seul sur des zones sensibles. Une gateway découple le modèle vocal du routage de conformité, rend les politiques testables et garde les données au minimum nécessaire.

---

## Consequences

### Positive

1. Les décisions peuvent être rejouées, testées et documentées.
2. Les webhooks peuvent être désactivés sans perdre la capacité de qualification locale.

### Negative

1. Un composant API doit être opéré et monitoré.

### Risks

1. Mauvaise classification amont de l'intention : limiter les actions exécutables et reprendre humainement les cas inconnus.
2. Indisponibilité du webhook n8n : retourner 503 et imposer une bascule humaine.

---

## Implementation

**Plan**:
1. Maintenir les politiques dans `app/policies.py` avec tests unitaires.
2. Garder les sources et échéances dans `data/` avec scripts de validation.
3. Bloquer la livraison si lint, type-check, tests, sécurité ou docs échouent.

**Validation Metrics**:
- [ ] Couverture de tests >= 85%.
- [ ] Aucun finding Bandit high/critical non traité.
- [ ] `mkdocs build --strict` vert.

---

## Review Trigger

**Next Review Date**: 2027-01-15
**Early Review Conditions**:
- Ajout d'un stockage persistant.
- Ajout d'une authentification utilisateur.
- Changement majeur du cadre AI Act, RGPD ou droit de la consommation.

**Review Owner**: Propriétaire du dépôt
