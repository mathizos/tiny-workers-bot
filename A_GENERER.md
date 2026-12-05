# Vidéos à générer

> **Consignes de Claude** (à lire à chaque session, elles priment sur MUSE.md) :
>
> Consignes du 5 décembre 2026 (mises à jour le soir) — **à appliquer dès cette session** :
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
> 8. **Merci pour le rapport.** Les échecs 012, 013 et 014 venaient du prompt : le mot « ponceuse orbitale » faisait apparaître une main humaine vers 0:13. Les ponceuses sont remplacées par des mini-machines sur roues conduites par les ouvriers, et la révélation finale est imposée sur les 3 dernières secondes. Les Reels 012 à 014 sont écartés, et de nouveaux Reels (018 à 025) ont des prompts corrigés.
> 9. **Crédits** : 400 restants, soit environ 10 vidéos. À ta prochaine session, fais au plus **8 vidéos** (avec les reprises) et garde le reste pour le logo. Écris une ligne `NOTE` si un même défaut revient malgré la correction.

Fichier mis à jour automatiquement. Réglages Higgsfield pour chaque vidéo : **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**.

Une fois générée : ajouter une ligne `NNN lien-direct.mp4` à la fin de [liens_videos.txt](liens_videos.txt), puis *Commit changes*.

## 018 — Coffee Maker (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size coffee maker. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the coffee maker is its real size and towers over them. Workers and the coffee maker never change size.

Shot 1: Wide establishing shot: the broken coffee maker lies on a grey metal workbench, damage clearly visible (cracks, chips, loose parts). A crowd of tiny workers walks in and surrounds it, pointing up at the damage.
Shot 2: Tiny workers set up a jobsite around it: yellow mini crane, scaffolding against the coffee maker, portable work lights on tripods, cable reels.
Shot 3: Demolition close-up: tiny workers with mini angle grinders (each grinder smaller than the worker holding it) throwing sparks, others clearing broken fragments with wheelbarrows.
Shot 4: The mini crane lifts a matching replacement part into place with chains.
Shot 5: Finishing: a tiny ride-on polishing machine driven by a worker glides over the repaired area, other workers wipe it, the surface becomes smooth and seamless.
Shot 6: Final reveal (last 3 seconds): the coffee maker fully restored and pristine, the crack completely gone, no damage left anywhere, workers standing proudly at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, grinders, drills, hammer taps, sanding, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

## 019 — Toy Train (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size toy train. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the toy train is its real size and towers over them. Workers and the toy train never change size.

Shot 1: Wide establishing shot: the broken toy train lies on a grey metal workbench, damage clearly visible (cracks, chips, loose parts). A crowd of tiny workers walks in and surrounds it, pointing up at the damage.
Shot 2: Tiny workers set up a jobsite around it: yellow mini crane, scaffolding against the toy train, portable work lights on tripods, cable reels.
Shot 3: Demolition close-up: tiny workers with mini angle grinders (each grinder smaller than the worker holding it) throwing sparks, others clearing broken fragments with wheelbarrows.
Shot 4: The mini crane lifts a matching replacement part into place with chains.
Shot 5: Finishing: a tiny ride-on polishing machine driven by a worker glides over the repaired area, other workers wipe it, the surface becomes smooth and seamless.
Shot 6: Final reveal (last 3 seconds): the toy train fully restored and pristine, the crack completely gone, no damage left anywhere, workers standing proudly at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, grinders, drills, hammer taps, sanding, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

## 020 — Jack-o'-Lantern (build)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size jack-o'-lantern. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the jack-o'-lantern is its real size and towers over them. Workers and the jack-o'-lantern never change size.

Shot 1: Wide establishing shot: raw materials piled on a grey metal workbench, tiny workers unroll a blueprint of a jack-o'-lantern.
Shot 2: Jobsite setup: yellow mini crane, forklifts carrying materials, scaffolding, work lights on tripods.
Shot 3: The structure rises: the crane lifts big pieces into place, workers guide them with ropes.
Shot 4: Welding sparks, workers bolting the upper sections from the scaffolding.
Shot 5: Finishing: workers paint and decorate, scaffolding comes down.
Shot 6: Final reveal: the finished jack-o'-lantern, workers celebrating at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, hammering, drilling, welding sparks, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

## 021 — Kite (rescue)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size kite. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the kite is its real size and towers over them. Workers and the kite never change size.

Shot 1: Wide establishing shot: the stuck, tangled kite on a grey metal workbench in a hopeless situation. Tiny workers rush in with flashing lights.
Shot 2: Rescue setup: mini crane, tow truck, ropes, flashing amber lights, work lights on tripods.
Shot 3: Teams pull ropes together in rhythm, the crane strains.
Shot 4: The kite starts to come free, workers cheer and keep pulling.
Shot 5: Workers check the kite carefully and fix the last small damage.
Shot 6: Final reveal: the kite free and working, workers cheering at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, sirens, winches, ropes creaking, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

## 022 — Ukulele (transformation)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size ukulele. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the ukulele is its real size and towers over them. Workers and the ukulele never change size.

Shot 1: Wide establishing shot: the old, faded ukulele on a grey metal workbench. Tiny workers walk in and look up at it.
Shot 2: Setup: mini sanding carts on wheels, spray guns, paint cans, masking tape rolls, work lights on tripods.
Shot 3: Workers mask areas with tape and prime the surface.
Shot 4: Workers spray bold new colours with spray guns.
Shot 5: Workers peel off the masking tape while a tiny ride-on polishing machine shines the new finish.
Shot 6: Final reveal: the ukulele transformed into a stunning custom piece, workers admiring it from its base, camera slowly pulling back.

Sound: continuous workshop ASMR, sanding, spray painting, polishing, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

## 023 — Golf Club (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size golf club. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the golf club is its real size and towers over them. Workers and the golf club never change size.

Shot 1: Wide establishing shot: the broken golf club lies on a grey metal workbench, damage clearly visible (cracks, chips, loose parts). A crowd of tiny workers walks in and surrounds it, pointing up at the damage.
Shot 2: Tiny workers set up a jobsite around it: yellow mini crane, scaffolding against the golf club, portable work lights on tripods, cable reels.
Shot 3: Demolition close-up: tiny workers with mini angle grinders (each grinder smaller than the worker holding it) throwing sparks, others clearing broken fragments with wheelbarrows.
Shot 4: The mini crane lifts a matching replacement part into place with chains.
Shot 5: Finishing: a tiny ride-on polishing machine driven by a worker glides over the repaired area, other workers wipe it, the surface becomes smooth and seamless.
Shot 6: Final reveal (last 3 seconds): the golf club fully restored and pristine, the crack completely gone, no damage left anywhere, workers standing proudly at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, grinders, drills, hammer taps, sanding, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

## 024 — Cassette Tape (rescue)

```
Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, on a grey brushed-metal workbench with screw holes, around a real everyday-size cassette tape. Quick cuts between shots, smooth slow camera moves.
Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the cassette tape is its real size and towers over them. Workers and the cassette tape never change size.

Shot 1: Wide establishing shot: the stuck, tangled cassette tape on a grey metal workbench in a hopeless situation. Tiny workers rush in with flashing lights.
Shot 2: Rescue setup: mini crane, tow truck, ropes, flashing amber lights, work lights on tripods.
Shot 3: Teams pull ropes together in rhythm, the crane strains.
Shot 4: The cassette tape starts to come free, workers cheer and keep pulling.
Shot 5: Workers check the cassette tape carefully and fix the last small damage.
Shot 6: Final reveal: the cassette tape free and working, workers cheering at its base, camera slowly pulling back.

Sound: continuous workshop ASMR, sirens, winches, ropes creaking, light upbeat background music.
No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark.
```

