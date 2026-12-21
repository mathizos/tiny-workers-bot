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
> 4. **Prompts refaits le 20 déc. (réécriture complète)** : les prompts de 018 à 025 sont maintenant très détaillés (vrais outils, vraies étapes, équipe mixte, dégât visible dès la 1re seconde). **Colle-les tels quels, sans rien changer ni ajouter.** Chaque vidéo doit montrer : le dégât en gros plan dès la 1re image, un outil adapté à chaque geste (pas d'outil inutile), des ouvriers toujours en mouvement, et à la fin l'objet réparé qui fonctionne (LED, lumière, mouvement).
>    **Bugs à refuser (une seule reprise)** : main, doigt ou bras humain, même flou ou une seconde ; ouvrier géant ou objet qui change de taille ; objet trop grand pour l'établi ; fin sans objet entièrement réparé ; **outil qui ne sert à rien pour l'étape décrite ou outil trop grand pour l'ouvrier** ; **ouvriers figés comme des figurines** ; **équipe qui n'est pas mixte (hommes et femmes de 20 à 50 ans, origines variées : jamais un plan où tous les ouvriers ont la même couleur de peau)** ; **outil dont la taille n'est pas réaliste par rapport à l'ouvrier (même proportions que dans la réalité)** ; **touches, boutons ou symboles inventés ou qui ne ressemblent pas à l'objet réel (ils doivent être fidèles à la réalité)** ; soudure ou ponçage sur une matière qui n'a aucun rapport. Si le défaut revient, écris une `NOTE` précise (numéro du plan + ce qui ne va pas) : elle me sert à corriger les fiches.
> 5. **Commentaires Instagram ET TikTok** : à chaque session, réponds aux commentaires de @tinyrepairshop sur Instagram **et sur le nouveau compte TikTok @tiny.repair.shop** (mêmes vidéos, publiées par Buffer depuis le 10 déc.). Commence par ceux des 3 dernières vidéos de chaque compte. Sur TikTok, passe par l'app ou le site TikTok, ou par l'onglet Community de Buffer si tu y as accès (le compte TikTok a autorisé Buffer à lire et répondre aux commentaires).
>    - Réponds dans la langue du commentaire, en **1 phrase courte**, sur un ton chaleureux et drôle, comme le chef de chantier des mini-ouvriers, avec 1 emoji au plus. Exemple : « The crew worked overtime on this one 👷 ».
>    - **Pose souvent une question** pour relancer, par exemple : « What should the tiny crew fix next? ».
>    - Note les **objets demandés** par les abonnés dans une ligne `NOTE IDEES objet1, objet2…` : je les ajoute à la banque d'idées.
>    - Si on demande si c'est de l'IA, **réponds honnêtement** : oui, les vidéos sont créées avec l'IA.
>    - **Ne réponds pas** au spam, aux insultes ni aux liens douteux (ignore-les, ou masque-les si c'est possible) ; ne promets rien (vente, partenariat) : signale-le à Mathis.
>    - Ne publie rien d'autre : pas de post, de story ni de message privé, et ne touche pas à Buffer.
> 6. **Rapport** à la fin de `liens_videos.txt`, dans le même commit que tes liens : `CREDITS`, `PRIX`, `NNN RATE raison`, `NOTE …`, plus `NOTE COMMENTAIRES n réponses Instagram, m réponses TikTok`.
> 7. **TEST COMPARATIF sur la lampe 020, pendant la session n°2** : lis `TEST_COMPARATIF.md` et suis-le à la lettre. En résumé : **A** = vidéo texte seul avec `reels/020/prompt_video.txt` (c'est aussi le Reel 020, une seule génération) ; **B** = 2 images Nano Banana (9:16) avec `reels/020/prompt_image.txt`, tu gardes la meilleure, puis Kling 3.0 image vers vidéo avec cette image en première image et **le même prompt que A** (une seule génération). Rapporte `TEST TEXTE`, `TEST PHOTO`, `TEST IMAGE`, `NOTE TEST prix image` et `CREDITS`. Ces 2 vidéos comptent dans les 5 générations de la session.
> 8. **Session n°2 limitée au test de la lampe (décision de Mathis, 20 déc.)** : génère **uniquement** la version A (Reel 020) et la version B du test, soit 2 vidéos + 2 images (~75 crédits + images). **Ne génère aucune autre vidéo** (018, 019, 021 à 025 attendent une autre session) ; garde les 3 générations restantes. Fais quand même les commentaires et le rapport.
> 9. **Nouveau petit test (21 déc., remplace les consignes 7 et 8 pour cette session)** : ouvre `tests/lampe_plan_par_plan/LISEZ_MOI_MUSE.md` et suis-le à la lettre : 4 images + 2 clips de 3 s sur la lampe, plafond **40 crédits**, rapport `TEST REF / DEFAUT / REPARE / FIN / PLAN1 / PLAN6` dans `liens_videos.txt`. Aucune autre vidéo.
> 10. **RÈGLE ABSOLUE (21 déc.) : aucune vidéo n'est générée à partir d'une image avant que Mathis ait validé cette image.** Génère d'abord les images, écris leurs liens dans `liens_videos.txt` (`TEST …` ou `IMAGE NNN …`), puis **ARRÊTE-TOI** et attends un message de Mathis disant « validé ». Les crédits de génération vidéo ne se dépensent jamais avant ce feu vert. En cas de doute : ne génère pas.
> 11. **TEST DE CHAÎNE (21 déc.)** : suis `tests/casque_6_plans/LISEZ_MOI_MUSE.md` (6 images du casque audio, via ChatGPT « Analyse des écouteurs », enregistrées dans le dépôt). 0 crédit Higgsfield, aucune vidéo. La consigne 10 (jamais de vidéo avant validation de Mathis) reste en vigueur.
> 12. **Version C, ukulélé 022 (21 déc.)** : suis `tests/ukulele_version_C/LISEZ_MOI_MUSE.md`. D'abord UNE image avec ChatGPT (0 crédit Higgsfield), puis STOP : la vidéo (37,5 crédits) ne se lance qu'après le « validé » de Mathis sur cette image.

Fichier mis à jour automatiquement. Réglages Higgsfield pour chaque vidéo : **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**.

Une fois générée : ajouter une ligne `NNN lien-direct.mp4` à la fin de [liens_videos.txt](liens_videos.txt), puis *Commit changes*.

## 018 — Coffee Maker (repair)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 fast cuts, dynamic camera with quick push-ins, shallow depth of field, cool light, grey metal workbench. The real-size coffee maker towers over tiny 2 cm workers, ALL of identical height, on the same plane as the coffee maker, none nearer the camera than it; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), each crew itself mixed; one acts, the other guides. ORANGE coveralls, WHITE hard hats. True-to-life scale tools (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Fast, energetic pace: workers run, carry, react; nobody frozen.
Follow the shot list literally, add nothing. Exactly one coffee maker in every shot, same orientation. Buttons and markings exactly like the real object, never invented. New part shown before fitting. Damage repaired by the end.

[0-2s] Macro on an unplugged drip coffee maker: a branching crack under the spout of the cold empty glass carafe, black handle on the right. A worker sweeps an inspection light over the crack, the second crew points at it.
[2-5s] Side view: a crew docks a padded lift cart flush with the cold warming plate and loops a strap around the carafe handle, sliding the whole cracked carafe onto the cart while the second crew steadies it. Soft scrape.
[5-8s] The cracked carafe rolls out to the left on its cart while a second cart enters from the right carrying an intact matching carafe with its black lid; both are clearly visible for a moment. Wheels rattle.
[8-10.5s] Track the new carafe sliding onto the plate under the brew basket on the strap; its lid presses up the spring-loaded drip stop while guides watch the gap. Soft click.
[10.5-12s] Cut to the same coffee maker, water and grounds already loaded, carts cleared: a worker pushes the existing rocker switch and the amber indicator lights up. Click.
[12-15s] Time cut, same angle as shot 1: dark coffee drips through the lid into the clear carafe, the level rising, the plate dry. Both crews point and cheer, arms raised.

SOUND: workshop ASMR, wheels rattling, strap scraping, soft click, switch click, then coffee dripping; upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

## 019 — Toy Train (repair)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 fast cuts, dynamic camera with quick push-ins, shallow depth of field, cool light, grey metal workbench. The real-size toy train towers over tiny 2 cm workers, ALL of identical height, on the same plane as the toy train, none nearer the camera than it; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), each crew itself mixed; one acts, the other guides. ORANGE coveralls, WHITE hard hats. True-to-life scale tools (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Fast, energetic pace: workers run, carry, react; nobody frozen.
Follow the shot list literally, add nothing. Exactly one toy train in every shot, same orientation. Buttons and markings exactly like the real object, never invented. New part shown before fitting. Damage repaired by the end.

[0-2s] Macro on a red toy steam locomotive derailed beside its track: the front wheel is bent outward on its axle and a coupling hook is snapped. A worker points at the wheel.
[2-5s] Two workers lever the locomotive up on a pry bar while a worker on a mini ladder loosens the axle nut with an open-end wrench; the second crew steadies the body with straps. Metal clinks.
[5-8s] A small crane lifts the bent axle out. From the right the second crew carries in a new straight axle with its wheel, held next to the old one for a clear comparison.
[8-10.5s] Workers press the new axle into its bearing with a brass drift and a small hammer, then seat the washer and tighten the nut with a ratchet and socket while others hold the body. Ratchet clicks.
[10.5-12s] A worker files a new brass coupling hook with a hand file, a second fixes it with two tiny screws using a screwdriver, a third dabs touch-up red paint with a fine brush.
[12-15s] Same angle as shot 1: the locomotive stands on the rails, wheel straight. The headlight turns on, a small puff of white smoke leaves the chimney and the train rolls forward; both crews wave, arms raised. Toy whistle.

SOUND: workshop ASMR, metal clinks, ratchet clicks, file scraping, small hammer taps, a toy-train whistle toot at the end; upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

## 020 — Desk Lamp (repair)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 quick cuts, slow smooth camera, shallow depth of field, soft cool light, grey metal workbench. The real-size desk lamp towers over tiny 2 cm workers; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), EACH crew itself mixed (never one crew of one group), the two crews working side by side; one acts, the other guides or steadies. ORANGE coveralls, WHITE hard hats. Tools are true-to-life scale models (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Nobody frozen, constant natural movement.
Follow the shot list literally, add nothing. Exactly one desk lamp in every shot, same orientation. Keys, buttons, markings exactly like the real object, never invented. New part shown before fitting. Initial damage repaired by the end.

[0-2s] Macro on a switched-off articulated black desk lamp: its head droops past a fixed wooden block. Rack focus to the gap behind the washer on the loose metal tilt pivot; a worker points at the gap. Creak.
[2-5s] A crew raises a padded screw jack under the lamp shade until the head is level while the second crew guides the rim by hand. Thread squeak.
[5-8s] Close side angle: a worker seats an open-end wrench on the left hex bolt head and holds it still while a guide aligns the washer on the opposite side. Metallic tick.
[8-10.5s] From the nut side, a worker turns a six-point socket on a ratchet clockwise in short strokes while the wrench holds the bolt; the washer seats flat. Distinct clicks.
[10.5-12s] Both tools are removed and the jack is lowered: daylight shows between the pad and the shade, which stays up on its own. Crews wheel the jack away.
[12-15s] Same angle as shot 1: a worker clicks the original switch, the bulb lights; a worker tilts the shade slightly with a guide line and releases it, the head holds. A warm pool of light on the wood block, both crews wave in the beam.

SOUND: workshop ASMR, creaks, thread squeak, wrench ticks, ratchet clicks, switch click, soft warm bulb buzz at the end; quiet upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

## 022 — Ukulele (repair)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 fast cuts, dynamic camera with quick push-ins, shallow depth of field, cool light, grey metal workbench. The real-size ukulele towers over tiny 2 cm workers, ALL of identical height, on the same plane as the ukulele, none nearer the camera than it; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), each crew itself mixed; one acts, the other guides. ORANGE coveralls, WHITE hard hats. True-to-life scale tools (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Fast, energetic pace: workers run, carry, react; nobody frozen.
Follow the shot list literally, add nothing. Exactly one ukulele in every shot, same orientation. Buttons and markings exactly like the real object, never invented. New part shown before fitting. Damage repaired by the end.

[0-2s] Macro on the spruce top of a ukulele: a long crack runs from the sound hole to the lower edge, the four nylon strings and the bridge untouched. A worker lays a ruler beside the crack, the second crew points.
[2-5s] Workers slide a thin spatula loaded with yellow wood glue (carpenter's PVA) into the crack and press the edges together while the second crew holds the top flat.
[5-8s] Wooden cauls go across the crack and padded small C-clamps are tightened on them, a thin bead of yellow wood glue squeezing out along the seam; a worker wipes it with a damp cloth.
[8-10.5s] Time cut, same angle: clamps removed, glue dry. A worker scrapes the dried glue bead with a cabinet scraper, then sands the seam along the grain with a sanding block while others brush the dust away.
[10.5-12s] The strings are masked with tape. A worker sprays clear lacquer over the seam with a small spray gun, a fine visible mist, the wood turning glossy while the second crew shields the edges. Spray hiss.
[12-15s] Same angle as shot 1: the crack is gone, the top glossy. A worker strums the strings with a plectrum, the body vibrates with a warm chord; both crews sway, arms raised.

SOUND: workshop ASMR, glue squelch, clamp clicks, scraper, sanding, spray gun hiss, a warm ukulele chord at the end; upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

## 023 — Toaster (repair)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 fast cuts, dynamic camera with quick push-ins, shallow depth of field, cool light, grey metal workbench. The real-size toaster towers over tiny 2 cm workers, ALL of identical height, on the same plane as the toaster, none nearer the camera than it; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), each crew itself mixed; one acts, the other guides. ORANGE coveralls, WHITE hard hats. True-to-life scale tools (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Fast, energetic pace: workers run, carry, react; nobody frozen.
Follow the shot list literally, add nothing. Exactly one toaster in every shot, same orientation. Buttons and markings exactly like the real object, never invented. New part shown before fitting. Damage repaired by the end.

[0-2s] Macro on a cold unplugged two-slot toaster: the cracked black plastic lever grip slides outward on its flat metal tab under a gentle tug. The plug lies on the bench. Plastic rattle.
[2-5s] A worker grips only the broken cap with padded pliers and pulls it horizontally toward the camera while the second crew steadies the toaster; the flat metal lever stays in its slot. Soft release.
[5-8s] Workers brush the metal tab clean with a short nylon brush, chips falling into a tray. The tray leaves and a matching new grip arrives on a cart from the right. No tool enters the bread slots.
[8-10.5s] Profile close-up: a height-adjustable cradle aligns the rectangular recess of the new grip with the flat tab while guides check the fit; the metal stem stays motionless.
[10.5-12s] Push the new grip straight onto the tab with a padded block until seated, then retract the block to show a flush fit. Small click.
[12-15s] Cut to the powered toaster with two bread slices loaded: a small rig presses the lever down and clears. Time cut to the end of the cycle: two golden slices and the lever pop up together with a clunk; both crews cheer, arms raised.

SOUND: workshop ASMR, plastic rattle, soft release, nylon brushing, small click, a lever clunk and a crisp pop at the end; upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

## 024 — Game Controller (repair)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 fast cuts, dynamic camera with quick push-ins, shallow depth of field, cool light, grey metal workbench. The real-size game controller towers over tiny 2 cm workers, ALL of identical height, on the same plane as the game controller, none nearer the camera than it; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), each crew itself mixed; one acts, the other guides. ORANGE coveralls, WHITE hard hats. True-to-life scale tools (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Fast, energetic pace: workers run, carry, react; nobody frozen.
Follow the shot list literally, add nothing. Exactly one game controller in every shot, same orientation. Buttons and markings exactly like the real object, never invented. New part shown before fitting. Damage repaired by the end.

[0-2s] Overhead macro on a powered-off game controller: a magnifier reveals a torn rubber edge on the left thumbstick cap, the intact right stick beside it for comparison. D-pad and buttons keep their real layout and symbols.
[2-5s] Workers loop a soft sling beneath the rigid rim of the torn cap and a tiny hoist lifts the whole removable cap straight up with a quiet pop; the metal post stays in its socket.
[5-8s] Side macro: workers sweep loose rubber crumbs outward from the bare seat with a small ESD brush into a catch tray, the bare post clearly visible. Dry brushing sound.
[8-10.5s] A matching new black cap is lowered on the sling, its underside framed right above the post; the second crew holds two guide lines to keep it centered.
[10.5-12s] The magnet pulls the cap into place with a crisp snap and the slack loop is slipped off; low angle shows both sticks at the same height.
[12-15s] Overhead again: a worker pulls the left stick sideways with a soft line and releases it twice, each time it springs back to center with the cap firmly attached. Both crews reel in the line and raise their arms. Two soft taps.

SOUND: workshop ASMR, dry brushing, quiet pop, crisp magnetic snap, two soft taps at the end; upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

## 025 — Cast Iron Pan (cleaning)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 fast cuts, dynamic camera with quick push-ins, shallow depth of field, cool light, grey metal workbench. The real-size cast iron pan towers over tiny 2 cm workers, ALL of identical height, on the same plane as the cast iron pan, none nearer the camera than it; sizes never change.
CREW: in EVERY shot two active crews of workers aged 20-50, men and women, mixed origins (light, olive, brown, dark skin), each crew itself mixed; one acts, the other guides. ORANGE coveralls, WHITE hard hats. True-to-life scale tools (a drill or hammer about a forearm long); heavy parts move with hoists or carts. Fast, energetic pace: workers run, carry, react; nobody frozen.
Follow the shot list literally, add nothing. Exactly one cast iron pan in every shot, same orientation. Buttons and markings exactly like the real object, never invented. New part shown before fitting. Damage repaired by the end.

[0-2s] Macro on a cast iron pan, handle on the right, covered in orange rust patches and a burnt black crust; a worker scrapes a clean streak with a scraper while the second crew points at the damage. Scraping sound.
[2-5s] A worker strips a section with an angle grinder fitted with a wire cup brush, a small shower of orange dust and metal sparks, a clear line between bare grey metal and rust; the second crew holds safety screens.
[5-8s] Workers scrub the bare metal with steel-wool pads while others pour soapy water from a bucket and a mini pressure washer rinses the foam away. Water splashing.
[8-10.5s] Same angle: two workers dry the pan with cloths and a heat gun until the iron is dull grey and bone dry, thin wisps of steam rising. Heat gun hum.
[10.5-12s] Workers spread a thin layer of cooking oil over the pan with brushes and wipe off the excess with cloths, the surface turning darker and shinier. Soft brushing.
[12-15s] Same angle as shot 1: the pan is deep black with a satin shine, no rust left. A few water drops fall and bead and sizzle, steam rising; both crews cheer, arms raised.

SOUND: workshop ASMR, scraper rasp, angle grinder, water splashing, heat gun hum, oil brushing, a final sizzle; upbeat music, no copyrighted music.
NEGATIVE: human hands, nothing entering from outside, full-size people, giant workers, size changes, invented or gibberish letters, symbols or buttons, overlay text, logos, watermark, weapons, gore, deformed or frozen figurines.
```

