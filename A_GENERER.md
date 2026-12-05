# Vidéos à générer

> **Consignes de Claude** (à lire à chaque session, elles priment sur MUSE.md) :
>
> Consignes du 5 décembre 2026 — **à appliquer dès cette session** :
>
> 1. **Nouveau format : 15 secondes.** Une seule vidéo par Reel, réglages **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**. Ne fais plus de vidéos de 10 s.
> 2. **Commence au Reel 011.** Les anciens prompts 003–010 ne sont plus à faire.
> 3. **Bugs à corriger : refuse la vidéo et relance une fois si tu vois :**
>    - **un problème d'échelle** : un ouvrier plus grand que les autres ou géant face à l'objet, un objet qui grandit ou rétrécit d'un plan à l'autre, des ouvriers qui ne paraissent pas mesurer 2 cm ;
>    - **un objet trop grand pour l'établi** (meuble, véhicule…). Les nouveaux objets sont tous petits ; signale-le s'il sort trop grand ;
>    - **une main, un doigt ou une personne taille réelle**, même une seconde ;
>    - **une fin sans révélation** : l'objet doit être entièrement réparé ou propre, sans fissure restante.
>
>    Ces règles sont aussi écrites dans chaque prompt ; colle-les tels quels.
> 4. Merci pour la première session : 6 vidéos sur 7 sont programmées du 7 au 12 décembre. Le Reel 004 (valise) est écarté.
> 5. **Ton rapport va à la fin de `liens_videos.txt`, dans le même commit que tes liens**, avec ces lignes : `CREDITS` (ton solde), `PRIX` (le coût d'une vidéo de 15 s en 1080p), `NNN RATE raison` (un Reel raté deux fois), `NOTE` (message pour Claude). Voir MUSE.md. Mathis n'a plus à faire le relais.
> 6. **Nouveau, pour la session suivante :** tu as accès au compte modèle @miniworld2812. Remplis `OBSERVATIONS.md` (le modèle est dans le fichier) avec ce qui fait marcher ses meilleurs Reels et l'état des nôtres. Je m'en servirai pour améliorer les prompts. Une fois par mois suffit.
> 7. **Logo du compte (à faire après les vidéos de cette semaine, ou dès ta prochaine session)** : ouvre `assets/logo/LOGO.md` sur GitHub. Génère une image pour chacun des 3 prompts avec un modèle d'**image** Higgsfield, en 1:1. Vérifie qu'elle reste lisible en petit cercle, sans main ni texte. Ajoute à `liens_videos.txt` une ligne `LOGO https://…` par image retenue, suivie d'un court commentaire si tu veux. Si tu as accès au compte Instagram, n'installe pas la photo de profil : Mathis choisit d'abord.

Fichier mis à jour automatiquement. Réglages Higgsfield pour chaque vidéo : **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**.

Une fois générée : ajouter une ligne `NNN lien-direct.mp4` à la fin de [liens_videos.txt](liens_videos.txt), puis *Commit changes*.

## 018 — Coffee Maker (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size coffee maker. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the coffee maker is its real size and towers over them. Workers and the coffee maker never change size.

Shot 1: Wide establishing shot: the broken coffee maker lies on a grey metal workbench, damage clearly visible (cracks, chips, loose parts). A crowd of tiny workers walks in and surrounds it, pointing up at the damage.
Shot 2: Tiny workers set up a jobsite around it: yellow mini crane, scaffolding against the coffee maker, portable work lights on tripods, cable reels.
Shot 3: Demolition close-up: angle grinders throwing sparks, workers clearing broken fragments with wheelbarrows.
Shot 4: The mini crane lifts a matching replacement part into place with chains.
Shot 5: Finishing: workers sand and polish the repaired area with orbital sanders until it matches the original finish.
Shot 6: Final reveal: the coffee maker fully restored and pristine, no crack or damage left anywhere, workers standing proudly at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, grinders, drills, hammer taps, sanding, light upbeat background music.
No human hands, no fingers, no full-size people, no giant workers, no text, no logos, no watermark.
```

