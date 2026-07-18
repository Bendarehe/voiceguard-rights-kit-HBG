<p align="center">
  <img src="docs/assets/brand/hbg-signature.webp" alt="Helix Bridge Group — Clarté, Décisions, Preuves" width="880">
</p>

# VoiceGuard Rights Kit

> **La couche de gouvernance qui sait quand un agent vocal peut répondre, quand il doit se taire et comment prouver la reprise humaine.**

VoiceGuard Rights Kit est conçu par **Helix Bridge Group** pour auditer, configurer et tester un agent vocal qui traite des demandes liées à une commande, un SAV ou une réclamation.

[Explorer l'expérience VoiceGuard](https://bendarehe.github.io/voiceguard-rights-kit-HBG/) · [Lire la méthode HBG](https://bendarehe.github.io/voiceguard-rights-kit-HBG/methode/) · [Examiner l'architecture](https://bendarehe.github.io/voiceguard-rights-kit-HBG/architecture/)

Il couvre quatre risques souvent séparés à tort :

1. droits des personnes au titre du RGPD ;
2. droits et information du consommateur ;
3. transparence lors d'une interaction avec une IA ;
4. preuve, traçabilité et reprise humaine.

Le kit ne certifie aucune solution « conforme par nature ». Il fournit des contrôles, scripts, preuves et critères de décision adaptés à la chaîne réelle : téléphonie, orchestrateur vocal, STT, LLM, TTS, CRM/ERP, e-mail et sous-traitants.

## Ce que contient le repo

- une expérience documentaire HBG publiée sur GitHub Pages ;
- un Decision Lab interactif relié aux politiques de la gateway ;
- une méthode de décision, du cadrage à la preuve ;
- une matrice de qualification B2B/B2C ;
- des scripts d'information vocale à deux niveaux ;
- un playbook d'exercice des droits ;
- un playbook réclamation / médiation ;
- un registre des sources officielles ;
- un calendrier réglementaire contrôlé par script ;
- 30 scénarios de tests adversariaux ;
- une API FastAPI de routage déterministe des demandes sensibles ;
- un workflow n8n d'exemple ;
- une classroom Skool premium complète : offre, modules, scripts vidéo, onboarding et séquence de lancement.

## Positionnement

VoiceGuard n'est pas un cabinet d'avocats automatisé. Le module empêche surtout l'agent vocal de :

- masquer qu'il s'agit d'une IA ;
- ignorer une demande d'accès, rectification ou opposition ;
- inventer une date de livraison ;
- décider seul d'un remboursement, d'une pénalité ou d'une annulation ;
- bloquer matériellement une réclamation ;
- transmettre des données à un mauvais interlocuteur ;
- conserver plus d'audio ou de transcription que nécessaire.

## Démarrage local

```bash
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
make install-dev
uvicorn app.main:app --reload
```

Documentation API : `http://localhost:8000/docs`

## Qualité locale

```bash
make lint
make typecheck
make security
make test
make validate
make docs-build
```

`make ci` exécute toute la chaîne bloquante utilisée par GitHub Actions.

## Expérience documentaire locale

```bash
make install-dev
mkdocs serve
```

## Déploiement GitHub en une commande

Après extraction du dossier :

```bash
git init
git add .
git commit -m "feat: initial VoiceGuard Rights Kit"
git remote add origin https://github.com/Bendarehe/voiceguard-rights-kit-HBG.git
git push -u origin main
```

Le workflow `docs.yml` construit le site en mode strict sur PR et publie GitHub Pages sur chaque push vers `main`.

## Déploiement Docker

```bash
docker compose up --build
```

## Modèle d'engagement recommandé

- **Diagnostic express** : 790 à 1 290 € HT ;
- **Audit + configuration + preuves** : 1 990 à 3 490 € HT ;
- **Classroom Skool en achat unique** : 990 USD ;
- **Tier Expert avec revue d'un cas** : 1 790 USD ;
- **Mise à jour réglementaire communautaire** : 79 USD/mois en upsell, uniquement si une veille réelle est assurée.

## Limites

- Le kit fournit un cadre de conformité opérationnelle, pas un avis juridique individualisé.
- La qualification finale dépend du secteur, du contrat, du public B2B/B2C, des données et des fournisseurs réellement utilisés.
- Les fichiers `data/source_registry.yaml` et `data/regulatory_calendar.yaml` doivent être revus avant chaque déploiement client.
- L'API doit recevoir des données minimisées. Ne pas transmettre de transcription complète, secret, moyen de paiement ou pièce d'identité brute.

## Licence

Licence propriétaire d'évaluation et d'usage interne. Voir [LICENSE.md](LICENSE.md).
