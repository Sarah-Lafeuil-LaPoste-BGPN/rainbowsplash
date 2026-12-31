# Objets 3D dans le tableau de bord (demande de la personne, 31/12/2026)

« pour le dashboard je voudrais réutiliser tous les objets 3D qu'on a sous la main ». Suivre cible.png (à gauche en cours de journée, à droite objectif atteint). Garder la mise en page et les textes actuels de la fenêtre, remplacer les pictogrammes plats. Verres et gourde : objets/verre-plein.png, verre-vide.png et gourde.png. Étoiles, réveil et zzz sont déjà dans l'application.

| Endroit | Objet |
|---|---|
| Menu | Aujourd'hui : soleil. Mes badges : couronne. Réglages : réveil. À propos : question. 26 pt |
| En-tête | matin : soleil. Après-midi : arc-en-ciel. Soir : bonnet |
| Objectif | au centre de l'anneau : gourde, puis étoile quand l'objectif est atteint |
| Semaine | verre plein ou vide, avec le nombre de verres écrit sous le jour. Jour sans verre : pas de « 0 » |
| Verres du jour | verre plein sur case bleu ciel #CDE9FB à contour plein #1B6FB3, heure dessous. À venir : verre vide, contour pointillé #55799B |
| Pauses | tasse, et zzz pendant une pause |
| Réglages | objectif : verre. Rappels : réveil. Pauses : tasse. Sons : casque (notes pour l'exemple). Badges : couronne. Langue : pensée |
| Badge ou récompense obtenus | étincelles |

Non utilisés, volontairement : plante fanée et orage. Ils feraient passer une journée légère pour un échec, contraire au ton du brief. La plante fleurie et les glaçons restent disponibles.

- Verres transparents : c'est la case (fond et contour plein ou pointillé, 3:1 au moins) qui distingue plein et vide, pas la couleur seule (RGAA 3.1 et 3.3).
- Objets décoratifs : ignorés par VoiceOver, le texte porte l'information. Libellés : « Verre de 9 h 40 », « 6 verres à venir ».
- Un objet par carte, sans animation en boucle. Images réduites à la taille utile pour ne pas alourdir l'application.
- L'onglet choisi garde son fond blanc, et le focus son contour. Au-delà de l'objectif, les verres continuent sur la ligne suivante.

## Rendus 3D définitifs (31/12/2026, fin d'après-midi)

objets/ contient maintenant les rendus de ses propres modèles 3D, en 512 px, matière de verre comprise. Ils remplacent toutes les anciennes images, y compris étoile, cœur, exclamation, réveil et zzz de l'application. Ne plus appliquer de correction de couleur aux verres.

- Cœur, étoile et exclamation : un seul fichier par objet, à réduire pour les petites tailles. exclamation_double existe aussi.
- plante-reprise puis plante-fleur : même pot, même place. Pas de plante assoiffée.
- eau/eclaboussure_2 à 5, en deux plans (arrière, avant), 990 x 780, même cadrage : elles remplacent splash_s, m, l et xl. Splash est toujours ENTRE les deux plans : il sort de l'eau. Le socle des étapes 3 et 4 est plus haut que celui des étapes 2 et 5 : descendre l'image d'environ 8 % de sa hauteur pour garder l'eau au même niveau.
- eau/eclaboussure_5_*_arc-en-ciel : remplacent splash_xl_*_arc-en-ciel (récompense).
- eau/gouttes : trois gouttes, pointes vers le bas, donc vers Splash quand elles jaillissent au-dessus de lui. Remplace splash_xs. goutte_1 et bulles : objets seuls.
- Verre vide, bulles et eau sont pâles sur fond clair en petit (moins de 58 px) : l'état se lit au contour et au texte, jamais à la seule image (RGAA 1.1, 3.1, 3.3).
