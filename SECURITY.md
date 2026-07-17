# Politique de sécurité

## Signalement

Signaler une vulnérabilité par un canal privé au propriétaire du dépôt. Ne jamais ouvrir une issue publique contenant des données d'appel ou des secrets.

Ne jamais ouvrir une issue publique contenant :

- données d'appel réelles ;
- transcriptions ;
- numéros de téléphone ou e-mails ;
- secrets Vapi, Twilio, n8n, CRM ou ERP ;
- références de commande réelles.

Désactiver immédiatement tout webhook exposé si une clé ou une URL secrète a été publiée.

## Contrôles attendus

- Rotation de `WEBHOOK_BEARER_TOKEN` après toute suspicion d'exposition.
- Revue de `data/source_registry.yaml` avant déploiement client.
- Exécution de `make security` et `make test` avant merge.
- Pas de stockage persistant sans nouvelle revue de menace.
