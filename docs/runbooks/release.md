# Runbook de release

## Préconditions

- `main` protégée avec revue obligatoire.
- Secrets GitHub et webhook vérifiés.
- `data/source_registry.yaml` et `data/regulatory_calendar.yaml` revus si le contenu client change.

## Validation

```bash
make install-dev
make ci
```

## Publication

1. Mettre à jour `CHANGELOG.md`.
2. Créer une branche courte depuis `main`.
3. Ouvrir une pull request avec preuves de validation.
4. Merger uniquement si tous les checks bloquants sont verts.
5. Vérifier que le workflow Docs construit le site. Déployer GitHub Pages seulement si le plan GitHub du dépôt le permet.

## Rollback

Pour un défaut applicatif, revert le commit ou la pull request fautive. Pour un incident de webhook, supprimer la variable `N8N_*_WEBHOOK_URL` ou désactiver le workflow n8n afin de forcer la reprise humaine.
