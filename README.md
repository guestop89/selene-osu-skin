# SELENE 2.3 · Mizuki

[**Télécharger le kit de création hors ligne**](downloads/SELENE-V2.3-Kit.zip?raw=1) · [Code source](sources/mizuki/selene.py) · [Signaler un problème](https://github.com/guestop89/selene-osu-skin/issues)

Créez **SELENE V2.3 - Mizuki** avec votre copie de *mizuki akiyama!* de **Sleepy + Aristia + Various**. Le kit inclut SELENE 2.2.1 et reprend dans votre fichier Mizuki l’orbe blanche, la traînée en points et 52 sons. Les anneaux pastel, la jauge lavande, la signature AzuRT, les « :3 » et les PP gothiques restent en place.

## Installation

1. Extrayez le ZIP du kit. Il faut Python 3.9 ou plus récent, sans paquet supplémentaire.
2. Placez votre fichier Mizuki `.osk` à côté de `selene.py`.
3. Sous Windows, lancez `Construire.cmd`. Sous macOS ou Linux, ouvrez un terminal dans ce dossier et lancez `python3 selene.py`.
4. Ouvrez `SELENE-V2.3-Mizuki.osk` dans osu! puis sélectionnez **SELENE V2.3 - Mizuki**.

Si Mizuki est déjà installé sous Linux avec osu!lazer, vous pouvez aussi lancer `python3 selene.py "$HOME/.local/share/osu/files"` dans le dossier du kit. Le programme lit les fichiers nécessaires sans toucher à la base de données du jeu.

Le traitement se fait sur votre machine. Le kit contient les empreintes des ressources de Mizuki. Il vérifie les 54 ressources locales et le contenu des 1 229 fichiers produits avant d’écrire le skin. Une édition incompatible est signalée. [Guide détaillé](sources/mizuki/LISEZ-MOI.txt) · [Empreintes des téléchargements](downloads/SHA256SUMS.txt)

## Versions précédentes

### SELENE 2.2.1 · AzuRT

[**Télécharger SELENE V2.2.1.osk**](downloads/SELENE-V2.2.1.osk) · [Signaler un problème](https://github.com/guestop89/selene-osu-skin/issues)

Ouvre le fichier dans osu! et sélectionne **SELENE V2.2.1**. Dans osu!lazer, active le HUD du skin pour afficher les PP en bas à gauche en mode osu!.

![Aperçu de la barre lavande, des anneaux pastel, de l’orbe blanche et des jugements de SELENE](assets/v221.png)

*Simulation hors jeu. L’import dans osu!lazer a été vérifié.*

- La barre de vie lavande passe de 214 × 2 à 412 × 8 pixels en résolution standard. L’ornement original et la signature AzuRT encadrent la jauge lumineuse.
- Le curseur prend la forme d’une orbe blanche à lumière diffuse, suivie d’une fine traînée violette.
- Les « :3 » animés indiquent un 100 en vert menthe et un 50 en bleu. Une croix rose indique un raté.
- Les anneaux multicolores, les chiffres blancs, les ailes animées et le compteur gothique sont conservés. Les coordonnées du HUD ont été corrigées pour lazer.

#### Build 2.2.1

Install Python 3, NumPy and Pillow with FreeType, then download [Z003 Medium Italic](https://github.com/ArtifexSoftware/urw-base35-fonts/blob/master/fonts/Z003-MediumItalic.otf). Run the following command from the repository root with the font file in that directory.

```sh
python sources/build-2.2.1.py downloads/SELENE-V2.1.osk downloads/SELENE-V2.2.1.osk Z003-MediumItalic.otf sources/SELENE-V2.0-sources.zip
```

### SELENE 2.1 · AzuRT

[**Télécharger SELENE V2.1.osk**](downloads/SELENE-V2.1.osk)

Ouvre le fichier dans osu! puis sélectionne **SELENE V2.1**. Les cercles et les départs de sliders affichent le numéro du combo en blanc. Un dégradé pastel passe du cyan à la lavande, au rose et au pêche sur chaque anneau. Les ailes animées restent visibles pendant le suivi du slider.

Dans **osu!lazer**, joue en mode osu! avec le HUD du skin activé. Les PP évoluent en direct au-dessus du combo, en bas à gauche. Le [compteur natif](https://github.com/ppy/osu/blob/master/osu.Game/Skinning/LegacyPerformancePointsCounter.cs) utilise les mêmes chiffres que le score. Les deux utilisent donc Grenze Gotisch Bold. Dans **osu!stable**, la numérotation fonctionne sans compteur de PP intégré.

![Simulation hors jeu des cercles et du compteur de PP au-dessus du combo](assets/v21.png)

*Aperçu hors jeu avec des valeurs d’exemple. L’import et le positionnement en partie restent à confirmer.*

Pour reconstruire la version 2.1 à partir de la 2.0, installe Python 3 et Pillow avec FreeType. Télécharge [Grenze Gotisch](https://github.com/google/fonts/tree/main/ofl/grenzegotisch) puis lance `python sources/build-2.1.py "GrenzeGotisch[wght].ttf"` depuis la racine du dépôt.

---

## SELENE 2.0 — osu! skin with animated slider wings

A custom osu! skin with white rings, translucent dark centers, multicolor prisms, a pearly cursor, and animated slider wings. Includes an .osk download, previews, and reconstruction sources. Uses the legacy skin format for osu!stable and osu!lazer, with different menu and HUD targets. In-client import and gameplay validation are still pending; the GIF below is a simulation, not gameplay footage. Independent project, not affiliated with osu!.

[Preview website](https://guestop89.github.io/selene-osu-skin/) · [Download .osk](https://github.com/guestop89/selene-osu-skin/raw/refs/heads/main/downloads/SELENE-V2.0.osk) · [Report compatibility feedback](https://github.com/guestop89/selene-osu-skin/issues)

<p align="center"><img src="favicon.svg" width="48" alt="SELENE"></p>
<h1 align="center">SELENE 2.0</h1>
<p align="center">La nuit, en rythme. Un skin osu! personnalisé pour AzuRT.</p>
<p align="center"><a href="https://guestop89.github.io/selene-osu-skin/">Découvrir la vitrine</a> · <a href="https://github.com/guestop89/selene-osu-skin/raw/refs/heads/main/downloads/SELENE-V2.0.osk">Télécharger le skin</a> · <a href="downloads/SELENE-V2.0-complet.zip">Pack complet</a></p>

![Aperçu général de SELENE 2.0](assets/v2-overview.jpg)

## Une nouvelle identité

- Anneaux blancs et centres sombres translucides.
- Prismes cyan, lavande, rose et or, légèrement agrandis.
- Curseur rond nacré et traînée violette courte.
- Ailes blanches de slider, animées et orientées suivant la trajectoire. Le prisme central garde son orientation.
- Signature AzuRT calligraphique au-dessus de la barre de vie lavande.
- Combo en Google Sans, environ 20 % plus petit, avec son rebond natif.

![Signature AzuRT et barre de vie](assets/v2-hud.png)

## En mouvement

![Simulation du slider avec prisme fixe](assets/v2-slider.gif)

Les 32 images des ailes utilisent la cadence native de la balle de slider, liée à sa vitesse dans lazer. Les aperçus sont composés à partir des fichiers du skin et l’animation est une simulation hors jeu.

![Prismes multicolores](assets/v2-prisms.png)

![Curseur et traînée violette](assets/v2-cursor.png)

## Installer

1. Télécharger [SELENE V2.0.osk](downloads/SELENE-V2.0.osk).
2. Ouvrir le fichier dans osu!, puis attendre son import.
3. Sélectionner **SELENE V2.0** dans les options de skin.

Le [pack complet](downloads/SELENE-V2.0-complet.zip) contient le skin, les aperçus, le guide et les sources de reconstruction. Les [sources](sources/SELENE-V2.0-sources.zip) sont aussi disponibles séparément. Les empreintes des téléchargements figurent dans [SHA256SUMS.txt](downloads/SHA256SUMS.txt).

## Compatibilité

Format legacy pour osu!stable et osu!lazer. Les menus visent surtout stable et le HUD personnalisé concerne lazer. Les tailles du curseur et du HUD dépendent des réglages du client. Le fond et les objets joués dépendent de la beatmap.

L’intégrité de l’archive, les PNG SD/HD, la conservation des 99 sons et des ressources mania, les animations et les liens ont été vérifiés. L’import et le gameplay dans un client osu! restent à confirmer. Voir le [guide](GUIDE.md) et les [notes de version](CHANGES.md).

## Crédits et versions précédentes

Personnalisation pour AzuRT. Ornements retravaillés depuis une référence fournie avec image_gen, puis intégrés et animés dans les ressources du skin. Les motifs constituent une interprétation de la référence. Signature en Z003 et combo en Google Sans, rasterisés en PNG. Aucun fichier de police n’est redistribué. Les contenus tiers conservent leurs crédits respectifs. Pas d’affiliation officielle avec osu!.

[SELENE V1.3 Glow](downloads/SELENE-V1.3-Glow.osk) · [Ribbon Edition](downloads/SELENE-Ribbon.osk)
