# Contribution

## Workflow attendu

1. Créer une branche courte depuis `main`.
2. Appliquer des commits conventionnels (`feat:`, `fix:`, `docs:`, `test:`, `ci:`).
3. Exécuter `make ci` avant toute pull request.
4. Documenter le risque et le rollback dans le template de PR.

## Règles réglementaires

Toute modification réglementaire doit :

1. citer une source officielle ;
2. indiquer la date de vérification ;
3. distinguer texte en vigueur, texte adopté non applicable et recommandation ;
4. préciser la portée B2B, B2C ou transversale ;
5. ajouter ou mettre à jour un scénario de test lorsque la règle a un impact opérationnel.

## Données interdites dans le dépôt

- transcriptions réelles ;
- numéros de téléphone, e-mails ou références de commande réels ;
- exports CRM/ERP ;
- secrets Vapi, Twilio, n8n, CRM ou ERP ;
- avis juridique client individualisé.
