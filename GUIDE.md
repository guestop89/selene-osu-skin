# SELENE 2.3 · Mizuki

[Créer le skin hors ligne](sources/mizuki/LISEZ-MOI.txt) · [Kit complet avec la base SELENE 2.2.1](downloads/SELENE-V2.3-Kit.zip)

Pour reconstruire le kit depuis le dépôt, exécutez `python3 sources/mizuki/package.py`. Pour créer votre skin directement depuis le dépôt, exécutez `python3 sources/mizuki/selene.py "chemin/vers/Mizuki.osk"`. Le résultat se trouve dans `sources/mizuki/`.

# SELENE 2.0

Télécharger SELENE-V2.0.osk, ouvrir le fichier dans osu!, puis choisir **SELENE V2.0** dans les options de skin.

## Le skin

Les anneaux blancs et les fonds sombres portent un prisme multicolore. Le curseur rond utilise sa traînée violette de 56 px. Sa taille inclut les marges transparentes, et reste réglable dans le client.

Les ailes sont dessinées sur les 32 images de la balle du slider. Le moteur gère leur apparition pendant le slider, leur disparition à sa fin et leur orientation selon la tangente. Dans lazer, la cadence des images dépend de sa vitesse. Le prisme est sur la couche native non rotative, et garde son orientation.

Le pseudo AzuRT utilise Z003, une écriture calligraphique au trait effilé. Le combo utilise Google Sans et des glyphes réduits d’environ 20 %, avec le rebond natif du client.

## Compatibilité et contrôle

Skin legacy pour stable et lazer. Les menus ciblent surtout stable. Le HUD personnalisé concerne lazer. Les tailles, les volumes et les réglages mania restent personnels.

L’archive, les dimensions et la transparence des PNG SD/HD, les 99 sons, les ressources mania et les liens ont été vérifiés. Les aperçus sont composés hors jeu et le GIF simule l’animation. L’import et le gameplay dans le client restent à confirmer.

## Sources

Extraire SELENE-V2.0-sources.zip et exécuter `python build.py` pour reconstruire le .osk depuis le skin de base et les ressources finales. Le script utilise uniquement la bibliothèque standard de Python.

## Crédits

Personnalisation pour AzuRT. Ornements créés ou retravaillés avec image_gen à partir d’une référence fournie, puis adaptés en PNG. Signature Z003 et combo Google Sans rasterisés. Les fichiers de police ne sont pas redistribués. Les contenus tiers conservent leurs crédits. Aucune affiliation officielle avec osu!.
