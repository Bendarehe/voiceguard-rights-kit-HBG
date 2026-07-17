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
