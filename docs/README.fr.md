<p align="center">
  <a href="https://rainbowsplash.app"><img src="images/banner-fr.webp" width="100%" alt="Splash vous rappelle de boire de l’eau. Une petite baleine-licorne sort la tête des vagues."></a>
</p>

<p align="center">
  <a href="https://rainbowsplash.app/telecharger/Splash-1.1.0.dmg"><img src="images/chip-download-fr.png" height="26" alt="Télécharger pour Mac"></a>
  <img src="images/chip-mac-fr.png" height="26" alt="macOS 14 et versions suivantes">
  <img src="images/chip-free-fr.png" height="26" alt="Gratuit">
  <img src="images/chip-lang-fr.png" height="26" alt="Anglais et français">
  <img src="images/chip-swift-fr.png" height="26" alt="Swift et SwiftUI">
  <img src="images/chip-data-fr.png" height="26" alt="Vos données restent sur votre Mac">
</p>

<p align="center">
  <a href="https://rainbowsplash.app"><strong>rainbowsplash.app</strong></a> · <a href="../README.md" lang="en" hreflang="en">Read in English</a>
</p>

# Splash pour Mac

Splash est une petite baleine-licorne qui vit sur le bureau de votre Mac. Toutes les 90 minutes, elle vous propose un verre d’eau. Vous répondez en un clic et elle retourne flotter dans son coin.

## Installer Splash

1. [Téléchargez Splash 1.1.0](https://rainbowsplash.app/telecharger/Splash-1.1.0.dmg) (fichier DMG, 10,7 Mo, gratuit).
2. Ouvrez le fichier, puis faites glisser Splash dans le dossier Applications.
3. Ouvrez Splash, qui vous salue depuis votre bureau.

Splash demande macOS 14 ou une version suivante, sur un Mac Intel ou Apple. L’application est signée et validée par Apple.

<details>
<summary>Vérifier le fichier téléchargé (SHA-256)</summary>

```
44db038e1aa0516689b4438502dcc5f7a5a8196e465f2b3cfd626a76b9a87dbf
```

</details>

## Un rappel, de la bulle au plongeon

<p align="center">
  <img src="images/reminder-fr.gif" width="720" alt="Animation : une bulle au-dessus de Splash annonce l’heure d’un verre d’eau. Après un clic sur « Ajouter un verre », Splash boit, puis saute dans une gerbe d’eau avec un cœur.">
</p>

C’est la démonstration du site, où vous pouvez [répondre vous-même à Splash](https://rainbowsplash.app/#essai).

Votre curseur reste à sa place et rien ne couvre votre travail. Pour ajouter un verre sans quitter votre application, appuyez sur <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd> (Contrôle, Option, Commande, V).

L’éclaboussure grandit à chaque verre, jusqu’au grand plongeon quand votre objectif est atteint :

<p align="center">
  <img src="images/splashes.webp" width="100%" alt="Cinq sauts côte à côte. Le premier fait trois gouttes, les suivants une gerbe d’eau de plus en plus haute avec des cœurs, le dernier une large éclaboussure avec des étoiles dorées.">
</p>

## Votre journée en un coup d’œil

<p align="center">
  <img src="images/today-fr.webp" width="760" alt="La page Aujourd’hui de Splash : 4 verres sur 6, prochain rappel à 15 h 15, 5,5 verres en moyenne par jour actif, l’heure de chaque verre et 3 pauses pour un total de 21 minutes.">
</p>

La fenêtre de l’application, avec des chiffres d’exemple. La moyenne ne compte que les jours où vous avez utilisé Splash : un jour de repos n’y change rien. Une plante pousse au fil de vos verres. Elle ne fane jamais.

Splash vous propose aussi une pause de 5 minutes après 60 minutes d’écran. Si un verre est prévu peu après, un seul rappel suffit pour les deux.

## Splash sait se taire

- Pendant un appel, le rappel attend que vous ayez raccroché.
- En plein écran, Splash s’efface.
- Sans réponse, Splash revient une fois, puis se repose.
- Les rappels ne s’accumulent pas quand vous êtes loin de votre Mac.
- Les jours de votre choix, comme le week-end, Splash se repose : ni mascotte, ni rappel, ni son. Vous pouvez la réveiller depuis la barre des menus, jusqu’à minuit.

Vous choisissez vos jours avec Splash, l’objectif du jour, le délai entre deux rappels, la taille de Splash et sa présence à l’écran, toute la journée ou seulement au moment du rappel.

## 12 badges à collectionner

<p align="center">
  <img src="images/badges.webp" width="100%" alt="Douze badges sur deux rangées : trois bleus pour les jours, trois dorés pour les objectifs, trois roses pour les pauses et trois badges surprise encore cachés derrière un point d’interrogation.">
</p>

Ils récompensent vos jours avec Splash (7, 30, 100), vos objectifs (1, 10, 50) et vos pauses (1, 50, 200). Trois autres sont une surprise. Les jours s’additionnent sans avoir à se suivre, et un badge obtenu se garde pour toujours.

## Pour tout le monde

- Toutes les actions sont dans la barre des menus et se font au clavier, avec des descriptions pour VoiceOver.
- Le texte peut être agrandi jusqu’à 200 %.
- Les animations peuvent être réduites dans les réglages.
- Les sons restent coupés tant que vous ne les activez pas.

## Vos données

Vos verres, vos pauses et vos badges sont enregistrés sur votre Mac. Il n’y a pas de compte à créer. Avec votre accord, Splash lit une fois par semaine le numéro de la dernière version sur son site. Rien d’autre ne sort de votre Mac.

## Ce que contient ce dépôt

Ce dépôt contient le site web, mis en ligne par Vercel à chaque modification de `main`. Le code de l’application Mac n’est pas ici.

| Dossier ou fichier | Contenu |
|---|---|
| `index.html`, `legal.html`, `404.html` | Les pages du site, en anglais et en français |
| `img/`, `fonts/` | Les images et les polices du site |
| `telecharger/`, `version.json` | L’application à télécharger et le numéro de sa dernière version |
| `sources/` | Les scripts qui produisent les pages, ainsi que les règles et les images transmises à l’application |
| `docs/` | Cette documentation et ses captures |

`sources/`, `docs/` et les fichiers de texte à la racine (présentation, journal des versions et licence) figurent dans `.vercelignore` : ils ne sont pas publiés sur le site.

## Journal des versions

Consultez [ce qui change à chaque version](CHANGELOG.fr.md).

## Licence

Le code de ce dépôt est sous [licence MIT](../LICENSE). La mascotte, les images, les sons, les textes du site et le nom « Splash » n’en font pas partie : tous droits réservés. Demandez l’autorisation avant de les réutiliser. Les polices Baloo 2 et Nunito sont sous licence SIL Open Font License.

## Crédits

Splash est un projet personnel de Theleaf, sans lien avec Apple. La mascotte est de Happy Fruit.

Une question ou une idée ? Écrivez à [happyfruitstudio@gmail.com](mailto:happyfruitstudio@gmail.com).
