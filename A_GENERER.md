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
>
> 14. **Version C, cafetière 018 (29 déc.)** : suis `tests/cafetiere_version_C/LISEZ_MOI_MUSE.md`. D'abord UNE image avec ChatGPT (0 crédit Higgsfield), puis STOP : la vidéo ne se lance qu'après le « validé » de Mathis sur cette image.
>
> 15. **4 images version C (30 déc.)** : génère UNIQUEMENT les 4 images de départ avec ChatGPT (0 crédit Higgsfield), une par objet, dans cet ordre : `tests/train_version_C/`, `tests/grillepain_version_C/`, `tests/manette_version_C/`, `tests/poele_version_C/` (suis le `LISEZ_MOI_MUSE.md` de chacun, étape 1 seulement). Enregistre chaque image dans `resultats/1_image_depart.png`, commit et push à chaque image, écris `NOTE TEST VERSION C <objet> image prête` dans liens_videos.txt. Puis **STOP** : aucune vidéo, aucun crédit Higgsfield avant le « validé » de Mathis sur chaque image.

Fichier mis à jour automatiquement. Réglages Higgsfield pour chaque vidéo : **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**.

Une fois générée : ajouter une ligne `NNN lien-direct.mp4` à la fin de [liens_videos.txt](liens_videos.txt), puis *Commit changes*.

## 025 — Cast Iron Pan (cleaning)

```
Photorealistic tilt-shift macro video, 9:16, 15 s, 6 quick shots, smooth camera, soft cool workshop light, grey brushed-metal workbench with screw holes. A real-size cast iron pan with its damage clearly visible from the first frame, and a crowd of tiny 2 cm workers, all of identical height, working on it at true scale.
CREW: 8 to 12 workers in every shot, on several levels (ladders, scaffolding, carts), men and women aged 20-50, mixed origins, ORANGE coveralls with reflective stripes, WHITE hard hats; one group acts, another guides. Nobody frozen, constant natural movement. Every shot is wide or medium: whole workers head to toe, each holding a small hand tool made for a 2 cm worker (about a forearm long).
Follow the shot list, add nothing. The cast iron pan keeps the same shape, size and orientation. Real buttons and markings only. The new part is shown before it is fitted. By the end the damage is repaired and the cast iron pan works.

[0-2s] Wide shot of a cast iron pan, handle on the right, covered in orange rust patches and a burnt black crust; a worker scrapes a clean streak with a scraper while the second crew points at the damage. Scraping sound.
[2-5s] A worker strips a section with an angle grinder fitted with a wire cup brush, a small shower of orange dust and metal sparks, a clear line between bare grey metal and rust; the second crew holds safety screens.
[5-8s] Workers scrub the bare metal with steel-wool pads while others pour soapy water from a bucket and a mini pressure washer rinses the foam away. Water splashing.
[8-10.5s] Same angle: two workers dry the pan with cloths and a heat gun until the iron is dull grey and bone dry, thin wisps of steam rising. Heat gun hum.
[10.5-12s] Workers spread a thin layer of cooking oil over the pan with brushes and wipe off the excess with cloths, the surface turning darker and shinier. Soft brushing.
[12-15s] Same angle as shot 1: the pan is deep black with a satin shine, no rust left. A few water drops fall and bead and sizzle, steam rising; both crews cheer, arms raised.

SOUND: workshop ASMR, scraper rasp, angle grinder, water splashing, heat gun hum, oil brushing, a final sizzle; upbeat music, no copyrighted music.
NEGATIVE: no human hands or fingers, no full-size tools or objects entering the frame, no full-size people, no giant workers, no size changes, no text overlays, no logos, no watermark, no weapons, no gore, no deformed figures.
```

