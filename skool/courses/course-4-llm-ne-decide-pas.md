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
