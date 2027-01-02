<p align="center">
  <a href="https://rainbowsplash.app"><img src="docs/images/banner-en.webp" width="100%" alt="Splash reminds you to drink water. A little unicorn whale pokes its head out of the waves."></a>
</p>

<p align="center">
  <a href="https://rainbowsplash.app/telecharger/Splash-1.1.0.dmg"><img src="docs/images/chip-download-en.png" height="26" alt="Download for Mac"></a>
  <img src="docs/images/chip-mac-en.png" height="26" alt="macOS 14 or later">
  <img src="docs/images/chip-free-en.png" height="26" alt="Free">
  <img src="docs/images/chip-lang-en.png" height="26" alt="English and French">
  <img src="docs/images/chip-swift-en.png" height="26" alt="Swift and SwiftUI">
  <img src="docs/images/chip-data-en.png" height="26" alt="Your data stays on your Mac">
</p>

<p align="center">
  <a href="https://rainbowsplash.app"><strong>rainbowsplash.app</strong></a> · <a href="docs/README.fr.md" lang="fr" hreflang="fr">Lire en français</a>
</p>

# Splash for Mac

Splash is a little unicorn whale that lives on your Mac’s desktop. Every 90 minutes, it suggests a glass of water. You answer in one click and it goes back to floating in its corner.

## Install Splash

1. [Download Splash 1.1.0](https://rainbowsplash.app/telecharger/Splash-1.1.0.dmg) (DMG file, 10.7 MB, free).
2. Open the file, then drag Splash into the Applications folder.
3. Open Splash. It says hello from your desktop.

Splash needs macOS 14 or later, on an Intel or Apple silicon Mac. The app is signed and notarized by Apple.

<details>
<summary>Check the downloaded file (SHA-256)</summary>

```
44db038e1aa0516689b4438502dcc5f7a5a8196e465f2b3cfd626a76b9a87dbf
```

</details>

## A reminder, from start to splash

<p align="center">
  <img src="docs/images/reminder-en.gif" width="720" alt="Animation: a bubble above Splash says “Time for a glass of water”. After a click on “Add a glass”, Splash drinks, then jumps in a splash of water with a heart.">
</p>

This is the demo from the website, where you can [answer Splash yourself](https://rainbowsplash.app/#essai).

Your cursor stays where it is and nothing covers your work. To add a glass without leaving your app, press <kbd>⌃</kbd> <kbd>⌥</kbd> <kbd>⌘</kbd> <kbd>V</kbd> (Control, Option, Command, V).

The splash grows with each glass, up to the big dive when you reach your goal:

<p align="center">
  <img src="docs/images/splashes.webp" width="100%" alt="Five jumps side by side. The first makes three drops, the next ones a taller and taller splash with hearts, the last one a wide splash with golden stars.">
</p>

## Your day at a glance

<p align="center">
  <img src="docs/images/today-en.webp" width="760" alt="The Today page in Splash: 4 glasses out of 6, next reminder at 15:15, 5.5 glasses on average per active day, the time of each glass, and 3 breaks for a total of 21 minutes.">
</p>

The app’s window, with example figures. The average only counts the days you used Splash, so a day off changes nothing. A plant grows as you drink. It never wilts.

Splash also suggests a 5-minute break after 60 minutes of screen time. If a glass is due soon, one reminder covers both.

## It knows when to keep quiet

- During a call, the reminder waits until you hang up.
- In full screen, Splash steps aside.
- Without an answer, it comes back once, then rests.
- Reminders do not pile up while you are away from your Mac.
- On the days you choose, such as the weekend, Splash rests: no mascot, no reminders, no sounds. You can wake it from the menu bar until midnight.

You choose your days with Splash, the daily goal, the time between reminders, the size of Splash and when it is visible: all day, or only for reminders.

## 12 badges to collect

<p align="center">
  <img src="docs/images/badges.webp" width="100%" alt="Twelve badges in two rows: three blue ones for days, three gold ones for goals, three pink ones for breaks, and three surprise badges still hidden behind a question mark.">
</p>

They reward your days with Splash (7, 30, 100), your goals (1, 10, 50) and your breaks (1, 50, 200). Three more are a surprise. Days add up without having to be in a row, and a badge you earn is yours to keep.

## Made for everyone

- Every action is in the menu bar and works from the keyboard, with descriptions for VoiceOver.
- Text can be enlarged up to 200%.
- Animations can be reduced in the settings.
- Sounds stay off until you turn them on.

## Your data

Your glasses, breaks and badges are saved on your Mac. There is no account. If you agree, Splash reads the latest version number on its website once a week. Nothing else leaves your Mac.

## What is in this repository

This repository holds the website, published by Vercel each time `main` changes. The Mac app’s code is not here.

| Folder or file | Contents |
|---|---|
| `index.html`, `legal.html`, `404.html` | The pages of the site, in English and French |
| `img/`, `fonts/` | The images and fonts used by the site |
| `telecharger/`, `version.json` | The app to download and its latest version number |
| `sources/` | The scripts that generate the pages, plus the rules and images handed to the app |
| `docs/` | This documentation and its screenshots |

`sources/`, `docs/` and the text files at the root (this page, the changelog and the license) are listed in `.vercelignore`, so they are not published on the site.

## Changelog

See [what changes in each version](CHANGELOG.md).

## License

The code in this repository is under the [MIT license](LICENSE). The mascot, the images, the sounds, the text of the website and the name “Splash” are not covered: all rights reserved. Please ask for permission before you reuse them. The Baloo 2 and Nunito fonts are under the SIL Open Font License.

## Credits

Splash is a personal project by Theleaf, not affiliated with Apple. The mascot is by Happy Fruit.

A question or an idea? Write to [happyfruitstudio@gmail.com](mailto:happyfruitstudio@gmail.com).
