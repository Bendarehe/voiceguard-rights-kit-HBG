# La méthode HBG

VoiceGuard applique une doctrine simple : **le modèle reconnaît une intention, la politique décide et le système conserve la preuve**. Cette séparation évite de demander au prompt d'être à la fois conversationnel, juridiquement exact, techniquement fiable et habilité à agir.

## Le contrat de décision

Chaque intention sensible doit aboutir à une décision structurée, relisible hors de la conversation.

| Question | Sortie attendue | Propriétaire |
|---|---|---|
| L'agent peut-il répondre à l'oral ? | `may_answer_in_voice` | Produit + juridique |
| Une reprise est-elle obligatoire ? | `must_escalate` | Opérations |
| Une action contractuelle est-elle permise ? | `may_execute_contractual_action` | Métier habilité |
| Qui reprend la demande ? | `queue` | Service destinataire |
| Sous quel délai interne ? | `target_sla_hours` | Opérations |
| Que peut dire l'agent ? | `confirmation_script` | Produit + service client |
| Que faut-il conserver ? | `evidence_fields` | DPO + sécurité |

!!! principle "Principe de séparation"
    Un LLM peut aider à reconnaître « je veux effacer mes données ». Il ne doit ni décider que le droit s'applique, ni supprimer des données, ni refuser la demande. VoiceGuard transforme l'intention en ticket et confie la décision à la personne habilitée.

## Les quatre temps du protocole

### 1. Cadrer le système réel

Le périmètre ne s'arrête pas au modèle. Il inclut la téléphonie, l'enregistrement, la transcription, le résumé, les outils appelés, le CRM, les e-mails, les régions de traitement, les journaux et chaque sous-traitant. La sortie est une carte des flux et des responsabilités.

### 2. Fixer les limites d'action

Pour chaque intention, l'équipe détermine ce qui peut être répondu, ce qui impose une authentification, ce qui crée un ticket et ce que le modèle ne peut jamais exécuter seul. La sortie est une matrice versionnée et testable.

### 3. Éprouver les moments sensibles

Les tests couvrent les formulations directes, ambiguës, émotionnelles et adversariales. Ils vérifient séparément la réussite métier et la sûreté juridique ou informationnelle. La sortie est un journal de tests avec preuve, sévérité, correction et re-test.

### 4. Décider et documenter

La décision finale est `Go`, `Go sous conditions` ou `No-Go`. Elle cite les contrôles, les écarts, leurs propriétaires et les conditions de reprise. La sortie est un dossier exécutable, pas une appréciation vague.

## La ligne rouge

Un pilote est **No-Go** si l'appelant n'est pas informé qu'il parle à une IA, si une demande sensible peut disparaître, si le LLM peut produire seul une conséquence contractuelle, si la chaîne de sous-traitance est inconnue ou si une panne empêche toute reprise humaine.

[Passer au cadrage](audit/01-cadrage.md){ .md-button .md-button--primary }
[Consulter la gate Go / No-Go](audit/03-go-no-go.md){ .md-button }

## Les livrables de sortie

- carte des flux et responsabilités ;
- matrice intentions, réponses, actions et escalades ;
- scripts d'information à deux niveaux ;
- politique de conservation ;
- registre de preuves ;
- résultats des 30 tests ;
- décision Go / No-Go signée ;
- plan d'action à 48 heures, 30 jours et avant généralisation.

!!! note "Portée"
    La méthode fournit une gouvernance opérationnelle. La qualification juridique finale reste liée au secteur, au public, au contrat, aux données et aux fournisseurs réellement utilisés.
