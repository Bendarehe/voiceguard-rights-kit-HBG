# Modèle de sécurité

## Données traitées

Le kit peut recevoir de la PII: nom, e-mail, téléphone, référence de commande, résumé d'appel et intention. Il ne doit pas recevoir de secret client, numéro de carte, mot de passe, transcription complète ou pièce d'identité brute.

## STRIDE résumé

| Menace | Risque | Contrôle |
|---|---|---|
| Spoofing | Un appelant prétend être le client | Niveau d'authentification explicite et reprise humaine pour toute divulgation sensible |
| Tampering | Payload enrichi avec champs inattendus | Modèles Pydantic en `extra="forbid"` |
| Repudiation | Contestation du traitement | `ticket_id`, `call_id`, intention, horodatage et champs de preuve |
| Information disclosure | Données dans les logs ou réponse vocale | Redaction, allowlist de champs vocaux, pas de stockage local |
| Denial of service | Webhook lent ou indisponible | Timeout borné, retour `503`, fallback humain |
| Elevation of privilege | Le LLM décide un remboursement ou une suppression | `may_execute_contractual_action=False` par défaut et escalade obligatoire |

## Secrets

`WEBHOOK_BEARER_TOKEN` est lu depuis l'environnement et traité comme secret Pydantic. Il ne doit jamais être commité. Les URLs webhook doivent être en HTTPS, sauf localhost pour le développement.

## Revue de sécurité

Revoir ce modèle dès qu'un des éléments suivants change:

- ajout d'un stockage persistant ;
- ajout d'une authentification utilisateur ;
- exposition publique de l'API ;
- intégration CRM/ERP avec données client étendues ;
- transfert de transcriptions complètes.
