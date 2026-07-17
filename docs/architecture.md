# Architecture

VoiceGuard Rights Kit est organisé comme une gateway FastAPI déterministe, complétée par des playbooks et des contrôles de sources.

## Frontières

| Zone | Rôle | Fichiers |
|---|---|---|
| Présentation | Endpoints HTTP, logs minimisés, delivery webhook | `app/main.py` |
| Domaine | Intentions, payloads, décisions | `app/models.py`, `app/policies.py` |
| Sécurité transversale | Redaction et configuration validée | `app/redaction.py`, `app/config.py` |
| Preuves | Sources, jalons, scénarios | `data/`, `scripts/` |
| Opérations | Docker, CI, docs, runbooks | `.github/`, `Dockerfile`, `docs/` |

## Flux principal

1. L'orchestrateur vocal qualifie une intention sensible.
2. Il envoie à `/v1/intake` un payload minimal: intention, identifiant d'appel, résumé et canal de suivi.
3. La gateway applique une politique déterministe.
4. Si une reprise humaine est nécessaire, la décision est envoyée au webhook configuré.
5. En cas d'échec du webhook, l'API retourne `503` pour déclencher une bascule humaine immédiate.

## Données personnelles

Le service évite de stocker les payloads. Les logs ne conservent que l'identifiant d'appel, l'intention, la file de traitement et un résumé redigé. Les transcriptions complètes ne sont pas nécessaires au fonctionnement de la gateway.

## Qualité de livraison

La CI bloque sur:

- lint et format Ruff ;
- type-check Mypy ;
- scan Bandit ;
- tests avec couverture minimale ;
- validation des sources et du calendrier ;
- build MkDocs strict.
