# Badges de Splash, à coder (validés le 31/12/2026)

Périmètre : 9 badges sur 12. La famille « Vos pauses » (et sa récompense) reste absente de l'écran tant que les pauses n'existent pas : pas de niche impossible à remplir. Prévoir sa place dans le code.

| id | FR | EN | Condition | Bulle FR | Bulle EN |
|---|---|---|---|---|---|
| jours-1 | Petite goutte | Little drop | 7 jours | Déjà 7 jours ensemble, merci ! | 7 days together already, thank you! |
| jours-2 | Belle averse | Lovely shower | 30 jours | 30 jours ensemble. Le jet arc-en-ciel est à vous | 30 days together. The rainbow splash is yours |
| jours-3 | Grand océan | Big ocean | 100 jours | 100 jours ensemble, quel bonheur ! | 100 days together, what a joy! |
| objectif-1 | Verre plein | Full glass | 1 objectif du jour atteint | Votre premier objectif est atteint, bravo ! | You reached your first goal, well done! |
| objectif-2 | Gourde fidèle | Faithful bottle | 10 objectifs | 10 objectifs atteints. La pluie d'étoiles est à vous | 10 goals reached. The star shower is yours |
| objectif-3 | Bonne étoile | Lucky star | 50 objectifs | 50 objectifs atteints, à votre rythme | 50 goals reached, at your own pace |
| moments-1 | Câlin | Cuddle | premier clic sur Splash | Oh, un câlin ! | Oh, a cuddle! |
| moments-2 | À votre rythme | Your own pace | objectif, horaires ou délai modifiés | Vos réglages, votre rythme | Your settings, your pace |
| moments-3 | Retrouvailles | Welcome back | retour après 7 jours ou plus sans Splash | Quel plaisir de vous revoir ! | So good to see you again! |

Objectif-3 et jours-3 débloqueront une tenue 3D plus tard : ne rien promettre à l'écran tant qu'elle n'existe pas.

## Règles
- Un « jour avec Splash » compte dès le premier verre du jour. Les compteurs s'additionnent, sans jours consécutifs.
- Un verre au-delà de l'objectif ne compte pour aucun badge. Rien sur un volume, une vitesse ou un record.
- L'objectif retenu est celui en vigueur au moment où il est atteint ; un objectif compte une fois par jour.
- Un badge obtenu reste acquis même si le dernier verre est annulé ; le compteur, lui, se corrige.
- Une seule annonce par jour. Les autres badges rejoignent la collection avec « Nouveau » / « New ».
- Annonce juste après un verre ajouté : fête habituelle, puis le badge au-dessus de Splash à la place des cœurs, puis bulle de 10 s avec « Voir mes badges » / « See my badges » et « Fermer » / « Close ». Elle reste ouverte tant que la souris ou le focus s'y trouve. Si Splash est masqué, en visio ou en plein écran : rien, seulement « Nouveau » dans la collection.
- VoiceOver, sans déplacer le focus : « Nouveau badge : Petite goutte. Déjà 7 jours ensemble, merci ! » / « New badge: Little drop. 7 days together already, thank you! »
- Badges déjà mérités par l'historique au premier lancement : dans la collection avec « Nouveau », sans annonce.
- Sans objectif, la famille « Vos objectifs » disparaît.

## Écran « Mes badges » / « My badges »
Rubrique de la fenêtre, voir maquette-mes-badges.html. Coffret de poche qui s'ouvre en deux (boîte à charnière des années 80), fonds bleu et bleu ciel. Familles : Vos jours avec Splash / Your days with Splash ; Vos objectifs atteints / Your goals reached ; Vos moments surprise / Your surprise moments.
- Résumé : « 2 badges sur 9. Un badge obtenu se garde pour toujours » / « 2 of 9 badges. Once earned, a badge is yours forever ».
- À venir : image « -a-venir », et le chemin fait : « 24 jours sur 30 » / « 24 of 30 days ». Surprise : « Surprise », « À découvrir » / « Surprise », « To discover ». Jamais la condition d'un badge surprise non obtenu.
- Obtenu : « Obtenu le 4 déc. » / « Earned Dec 4 ». Détail sous le coffret, sans fenêtre de plus.
- Récompense : « Activer le jet arc-en-ciel » / « Turn on the rainbow splash », puis « Désactiver… » / « Turn off… ». Idem pluie d'étoiles / star shower. Désactivées tant qu'on ne les active pas.
- Réglage coché par défaut : « Afficher les badges » / « Show badges ». Aide : « Vos badges restent enregistrés sur votre Mac, même masqués » / « Your badges stay saved on your Mac, even when hidden ».
- Si un « Tout effacer » existe, il efface aussi les badges et sa confirmation le dit.

## Récompenses
- Jet arc-en-ciel : splash_*_arc-en-ciel.png remplacent les 5 jets d'eau des fêtes.
- Pluie d'étoiles : accompagne l'objectif atteint, avec les étoiles déjà présentes. Mouvement réduit : fondu, sans chute.

## Accessibilité
Nom et état écrits sous chaque badge, image ignorée par VoiceOver. Chaque badge est un bouton avec état sélectionné annoncé, contour de focus foncé de 3 px. Textes à 4,5:1 au moins, contours à 3:1. Aucune étincelle clignotante ; mouvement réduit : badge en fondu. Texte agrandi sans coupure.
