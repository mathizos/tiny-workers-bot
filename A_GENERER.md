# Vidéos à générer

> **Consignes de Claude** (à lire à chaque session, elles priment sur MUSE.md) :
>
> Consignes du 5 décembre 2026 (soir), complétées le 8 décembre — elles remplacent les précédentes :
>
> 0. **Urgent, 8 décembre : dès que tu lis ceci**, regarde ton solde Higgsfield et ajoute à la fin de `liens_videos.txt` la ligne `CREDITS <solde>`, ainsi que `NOTE RENOUVELLEMENT jj/mm` si tu connais la date de renouvellement. Fais-le dans un commit à part, **même si tu ne génères aucune vidéo aujourd'hui**.
>
> 1. **Logo : c'est réglé.** Ne dépense plus de crédits pour le logo et ignore `assets/logo/LOGO.md`.
> 2. **Format** : une vidéo par Reel, **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**. Suis l'ordre d'`A_GENERER.md`. Les prochains Reels sont **018 à 025**.
> 3. **Échéancier des crédits** (détail dans `ECHEANCIER.md`) :
>    - **Session n°2, à faire dès que possible, au plus tard le dimanche 20 décembre** (prévue le 13, pas encore faite) : **5 générations maximum**, reprises comprises (~190 crédits). Sans elle, il n'y aura plus de vidéo à publier après le 23 décembre.
>    - **Session n°3, dimanche 27 décembre** : dépense **tout** le reste. Si le reste ne suffit pas pour 15 s, fais une vidéo de 10 s (25 crédits). L'objectif est d'arriver à 0 crédit avant le renouvellement du 4 janvier : les crédits non dépensés sont perdus.
>    - **À partir du lundi 4 janvier** : une session **chaque lundi**, **8 générations** (300 crédits) : les 4, 11, 18 et 25 janvier. Le 25 janvier dépense tout le reste. Même rythme chaque mois après le renouvellement du 4.
>    - **Confirme la date de renouvellement** de l'abonnement Higgsfield avec une ligne `NOTE RENOUVELLEMENT jj/mm`. Je suppose le 4 de chaque mois.
> 4. **Prompts refaits le 21 déc. (réécriture complète)** : les prompts de 018 à 025 sont maintenant très détaillés (vrais outils, vraies étapes, équipe mixte, dégât visible dès la 1re seconde). **Colle-les tels quels, sans rien changer ni ajouter.** Chaque vidéo doit montrer : le dégât en gros plan dès la 1re image, un outil adapté à chaque geste (pas d'outil inutile), des ouvriers toujours en mouvement, et à la fin l'objet réparé qui fonctionne (LED, lumière, mouvement).
>    **Bugs à refuser (une seule reprise)** : main, doigt ou bras humain, même flou ou une seconde ; ouvrier géant ou objet qui change de taille ; objet trop grand pour l'établi ; fin sans objet entièrement réparé ; **outil qui ne sert à rien pour l'étape décrite ou outil trop grand pour l'ouvrier** ; **ouvriers figés comme des figurines** ; **équipe qui n'est pas mixte (hommes et femmes de 20 à 50 ans, origines variées : jamais un plan où tous les ouvriers ont la même couleur de peau)** ; **outil dont la taille n'est pas réaliste par rapport à l'ouvrier (même proportions que dans la réalité)** ; **touches, boutons ou symboles inventés ou qui ne ressemblent pas à l'objet réel (ils doivent être fidèles à la réalité)** ; soudure ou ponçage sur une matière qui n'a aucun rapport. Si le défaut revient, écris une `NOTE` précise (numéro du plan + ce qui ne va pas) : elle me sert à corriger les fiches.
> 5. **Commentaires Instagram ET TikTok** : à chaque session, réponds aux commentaires de @tinyrepairshop sur Instagram **et sur le nouveau compte TikTok @tiny.repair.shop** (mêmes vidéos, publiées par Buffer depuis le 10 déc.). Commence par ceux des 3 dernières vidéos de chaque compte. Sur TikTok, passe par l'app ou le site TikTok, ou par l'onglet Community de Buffer si tu y as accès (le compte TikTok a autorisé Buffer à lire et répondre aux commentaires).
>    - Réponds dans la langue du commentaire, en **1 phrase courte**, sur un ton chaleureux et drôle, comme le chef de chantier des mini-ouvriers, avec 1 emoji au plus. Exemple : « The crew worked overtime on this one 👷 ».
>    - **Pose souvent une question** pour relancer, par exemple : « What should the tiny crew fix next? ».
>    - Note les **objets demandés** par les abonnés dans une ligne `NOTE IDEES objet1, objet2…` : je les ajoute à la banque d'idées.
>    - Si on demande si c'est de l'IA, **réponds honnêtement** : oui, les vidéos sont créées avec l'IA.
>    - **Ne réponds pas** au spam, aux insultes ni aux liens douteux (ignore-les, ou masque-les si c'est possible) ; ne promets rien (vente, partenariat) : signale-le à Mathis.
>    - Ne publie rien d'autre : pas de post, de story ni de message privé, et ne touche pas à Buffer.
> 6. **Rapport** à la fin de `liens_videos.txt`, dans le même commit que tes liens : `CREDITS`, `PRIX`, `NNN RATE raison`, `NOTE …`, plus `NOTE COMMENTAIRES n réponses Instagram, m réponses TikTok`.

Fichier mis à jour automatiquement. Réglages Higgsfield pour chaque vidéo : **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**.

Une fois générée : ajouter une ligne `NNN lien-direct.mp4` à la fin de [liens_videos.txt](liens_videos.txt), puis *Commit changes*.

## 018 — Coffee Maker (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size coffee maker towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: the clear water tank of the broken coffee maker with a long crack leaking drops, and the snapped lid hinge. Two workers hurry in at the frame edges, one points at the crack.
[2-5s] Crew sets up: a worker on a mini ladder unscrews the back panel with a cordless Phillips screwdriver, a crane hook is clipped to the tank handle.
[5-8s] The mini crane lifts the cracked tank out while two workers steady it with ropes; a worker sponges the spilled water.
[8-10.5s] The crane lowers a new clear tank into place; a worker runs a bead of silicone around the tank seat with a mini caulking gun, another smooths it with a plastic spatula.
[10.5-12s] A worker drives a new hinge pin through the lid hinge with a small hammer and a pin punch held by a colleague; the lid swings shut smoothly.
[12-15s] Crack gone, tank full of water. A worker flips the power switch, the green LED lights up, hot coffee drips into the glass jug and steam curls up; workers cheer, camera pulls back.

SOUND: workshop ASMR, cordless screwdriver whirr, hammer taps on metal, silicone gun clicks, water gurgling then coffee dripping, a soft happy beep at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

## 019 — Toy Train (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size toy train towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: a red toy steam locomotive derailed beside its track, the front wheel bent off its axle, the coupling hook snapped, red paint chipped. A worker runs in and points at the wheel.
[2-5s] Crew arrives: two workers lever the locomotive up with a pry bar; another loosens the axle nut with an adjustable wrench.
[5-8s] The mini crane lifts the bent axle out; a worker holds it next to a new straight axle to compare, then nods to the others.
[8-10.5s] A worker presses the new axle and wheel in with a small hammer and a brass drift; another tightens the axle nut with a socket wrench.
[10.5-12s] At the front, a worker files a new brass coupling hook to shape with a hand file, a second fixes it with two tiny screws using a screwdriver, a third dabs touch-up red paint with a fine brush.
[12-15s] Locomotive back on the rails, wheel straight, paint perfect. The headlight turns on, white smoke puffs from the chimney and the train rolls forward along the track; workers wave and cheer, camera pulls back.

SOUND: workshop ASMR, metal clinks, wrench ratchet, file scraping, small hammer taps, a little toy-train whistle toot at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

## 020 — Desk Lamp (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size desk lamp towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: the head of a black articulated desk lamp drooping down, the bulb blackened and burnt, one arm spring snapped and dangling, frayed wire visible. A worker hurries in, pointing up.
[2-5s] Crew sets up: a ladder against the lamp arm, a worker loosens the pivot bolt with an open-end wrench while two others hold the drooping head up with a pole.
[5-8s] Two workers hook a new steel spring onto the arm pins with needle-nose pliers, pulling it with a lever bar; the arm rises and holds.
[8-10.5s] A worker strips the frayed wire with mini wire strippers, twists the copper ends together and slides on heat-shrink tubing; another shrinks it with a heat gun.
[10.5-12s] A worker at the top of the ladder unscrews the burnt bulb and screws in a new clean bulb; another wipes the lampshade with a cloth.
[12-15s] The lamp stands upright and steady. A worker flips the switch, the bulb glows warm gold and lights the whole workbench with long shadows of the workers; they cheer, camera pulls back.

SOUND: workshop ASMR, wrench clicks, spring twang, soft electrical hum, switch click, a warm bulb buzz at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

## 021 — Headphones (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size headphones towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: black over-ear headphones with a cracked headband hinge, a torn ear pad leaking foam and a loose cable. A worker rushes in and points at the crack.
[2-5s] Crew sets up: a worker drills two pilot holes beside the crack with a hand drill while a colleague holds a small steel splint plate in place with a clamp.
[5-8s] Workers screw the splint plate on with four small screws using screwdrivers, then spread epoxy into the crack with a spatula.
[8-10.5s] Two workers peel the torn ear pad off with a plastic spatula; the crane lowers a new leather ear pad, a worker brushes contact glue around the rim and presses it on.
[10.5-12s] A worker solders the loose wire back onto the speaker terminal with a soldering iron and tin solder wire, a wisp of solder smoke rising; another slides heat-shrink over the joint.
[12-15s] Headphones whole and pristine. A blue LED ring pulses on, a faint ripple of light spreads across the workbench; workers cheer and sway to the music, camera pulls back.

SOUND: workshop ASMR, hand drill whirr, screwdriver clicks, solder sizzle, soft rubbing of leather, a short warm bass note at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

## 022 — Ukulele (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size ukulele towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: the spruce top of a ukulele with a long crack running from the sound hole to the edge, the bridge lifted off the body at one end. A worker walks into frame and points at the crack.
[2-5s] Crew sets up: workers slide a thin spatula loaded with yellow wood glue (carpenter's PVA) into the crack, press it closed and clamp it with small C-clamps and wooden cauls.
[5-8s] A worker with a headlamp climbs through the sound hole and glues a thin spruce patch across the crack with yellow wood glue and a brush while colleagues hold the top flat.
[8-10.5s] Bridge re-glued: a worker brushes on yellow wood glue, two workers press the bridge down and fasten two C-clamps; excess glue wiped off with a damp cloth.
[10.5-12s] Finishing: a worker scrapes off the dried glue with a cabinet scraper and sands with a sanding block; another sprays clear lacquer with a small spray gun.
[12-15s] Ukulele flawless and glossy, crack gone. A worker strums the strings with a plectrum, the body vibrates gently with a warm golden glow; workers cheer, camera pulls back.

SOUND: workshop ASMR, wood scraping, clamps tightening, spray gun hiss, then a warm ukulele chord at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

## 023 — Toaster (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size toaster towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: inside the slot of a chrome toaster, the heating element is blackened and snapped, the side panel dented, crumbs everywhere. A worker leans in with a flashlight.
[2-5s] Crew sets up: two workers unscrew the side cover with nut drivers; a third pulls out the stuck crumb tray and sweeps the crumbs with a small brush.
[5-8s] A worker taps the dent out from inside with a small body hammer while another braces the outside with a dolly block; two others pull the snapped element out with pliers.
[8-10.5s] The crane lowers a new heating element into the slot; workers slide it in and fasten it with two tiny screws using screwdrivers.
[10.5-12s] Workers polish the chrome side with polish paste and soft cloths, rubbing in circles until it mirrors the work lights.
[12-15s] Toaster gleaming, dent gone. A worker pushes the lever down, the elements glow orange-red, two golden slices of toast pop up with a wisp of steam; workers cheer, camera pulls back.

SOUND: workshop ASMR, nut driver ratchet, small hammer taps on metal, cloth rubbing, the toaster lever clunk and a crisp pop at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

## 024 — Game Controller (repair)

```
Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, soft cool light, grey brushed-metal workbench. The real-size game controller towers over tiny 2 cm workers (coin-on-edge height); sizes never change.
CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), several skin tones visible in every shot, never a uniform group. All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.
Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real object (real layout, real symbols), never invented.

[0-2s] Macro close-up: a white game controller with the standard four-button layout, a snapped thumbstick stump, a cracked shell and a missing button. A worker runs in and points at the stump.
[2-5s] Two workers unscrew the back shell with mini Phillips screwdrivers while another pries the shell open with a plastic spudger; the green circuit board appears.
[5-8s] On the board a worker melts the old thumbstick solder joints with a soldering iron while a colleague sucks the solder away with a desoldering pump; a small wisp of smoke rises.
[8-10.5s] The crane lowers a new thumbstick onto the board; a worker solders its pins with the iron and tin solder wire while another holds it steady with tweezers.
[10.5-12s] Workers press a new button in with their palms, fit the shell back on and tighten the screws; a worker wipes the shell with a cloth.
[12-15s] Controller whole and pristine. A blue light bar glows and the controller gives a small vibration that makes the workers wobble and laugh; workers cheer, camera pulls back.

SOUND: workshop ASMR, screwdriver clicks, plastic snap of the shell, solder sizzle, a short buzzing vibration and a happy start-up chime at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, gore, deformed or frozen figurine poses.
```

