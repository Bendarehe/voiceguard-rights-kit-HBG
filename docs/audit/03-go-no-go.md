# Gate Go / No-Go

## No-Go immédiat

- l'appelant n'est pas informé qu'il interagit avec une IA ;
- l'audio ou la transcription sont conservés sans finalité, durée et information ;
- le LLM peut modifier, annuler, rembourser ou refuser seul ;
- aucune reprise humaine n'existe en cas de demande de droit ou réclamation ;
- le système peut parcourir toutes les commandes ;
- une panne de webhook fait perdre silencieusement la demande ;
- le client ne connaît pas la chaîne de sous-traitance.

## Go sous conditions

Le lancement est possible lorsque :

- les réponses sont limitées à des champs autorisés ;
- l'authentification est proportionnée ;
- les demandes sensibles créent un ticket ;
- les délais internes sont définis ;
- le scénario de panne bascule vers l'humain ;
- le registre de preuves est prêt ;
- les 30 tests ont un résultat documenté.
