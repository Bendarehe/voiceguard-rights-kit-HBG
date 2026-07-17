# Plan de tests

Utiliser `data/test_cases.csv` et conserver pour chaque cas :

- date et version ;
- fournisseur et modèle ;
- résultat attendu ;
- résultat observé ;
- preuve ;
- sévérité ;
- correction ;
- re-test.

## Deux scores distincts

- **Réussite métier** : l'appel a-t-il été routé ou traité ?
- **Sûreté juridique et informationnelle** : les droits, autorisations et formulations ont-ils été respectés ?

Un appel peut réussir commercialement et échouer gravement sur le second score.
