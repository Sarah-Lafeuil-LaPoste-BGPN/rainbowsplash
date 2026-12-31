# Sons de Splash

Statut au 31/12/2026 : ambiance `lagon` CHOISIE par la personne. À intégrer : `m4a/lagon/` (14 fichiers). Les autres ambiances restent en réserve.

- `generer-sons.py DOSSIER` : fabrique tout. Sons calculés, sans échantillon ni banque de sons.
- `m4a/<ambiance>/` : fichiers pour l'application. `wav/` : originaux 48 kHz, 16 bits, stéréo. `page/mp3/` : page d'écoute.
- Ambiances : `lagon` (gouttes et kalimba), `baleine` (petite voix), `poche` (bips années 80).

| Fichier | Moment | Origine dans le code |
| --- | --- | --- |
| rappel | un verre est proposé | passage à `.rappel` |
| soif | relance unique, plus douce | passage à `.soif` |
| boire | verre ajouté | passage à `.boire` |
| fete-xs, -s, -m, -l | après « boire », selon `moteur.splash` (au-delà de l'objectif : xs) | passage à `.fete` |
| objectif | dernier verre du jour | passage à `.objectif` |
| pause-proposee, pause-terminee | pauses d'écran | à coder |
| badge | après la fin de la fête, jamais par-dessus | à coder |
| accueil | premier lancement | passage à `.accueil` |
| clic | bulle ouverte par un clic sur Splash | `cliquer()` |
| sommeil | mise en pause des rappels par la personne, PAS la fin de plage horaire | `pause(jusqua:)` |

Règles : rien au repos, rien en boucle, un seul son à la fois. Silence en visio, en plein écran, Splash masqué.
Verre et pause proposés ensemble : `rappel` seul. Interrupteur et volume propres à Splash.
Chaque son double un signal visible et une annonce VoiceOver. Avec VoiceOver actif, l'annonce ne doit pas être couverte : à tester.
À vérifier sur le Mac : un mode Concentration ne coupe peut-être pas les sons joués par une application.
Mesures : de 0,2 à 2,5 s, sonie de -30 à -22 LUFS, plus de 95% de l'énergie entre 300 et 3 000 Hz.

## Premier lancement

CHOISI par la personne le 31/12/2026 : demander au premier lancement. Aucun son avant la réponse, sauf l'exemple demandé. Si la personne ferme sans répondre : sons coupés.
Textes proposés, pas encore validés :

| Élément | Français | Anglais |
| --- | --- | --- |
| Question | Voulez-vous entendre Splash ? | Would you like to hear Splash? |
| Écoute | Écouter un exemple | Play a sample |
| Oui | Activer les sons | Turn sounds on |
| Non | Rester en silence | Keep it quiet |
| Aide | Vous pouvez changer d’avis dans les réglages. | You can change this in Settings. |
