# VERSION C, Ukulélé (Reel 022) : 1 seule image par ChatGPT Astra, puis 1 vidéo de 15 s par Higgsfield

Principe : on génère **uniquement la première image** avec ChatGPT, puis on l'utilise comme image de départ de la vidéo complète (15 s, 6 plans) avec le prompt de Claude. Pas d'image par plan.

## Étape 1 : l'image (0 crédit Higgsfield)
1. Ouvre la conversation ChatGPT « Analyse des écouteurs ». Joins `tests/lampe_6_plans/REF.png` (équipe).
2. Colle `1_image_depart.txt` tel quel. 2 essais maximum.
3. Enregistre l'image dans `tests/ukulele_version_C/resultats/1_image_depart.png`, commit et push.
4. Écris `NOTE TEST VERSION C image prête` dans `liens_videos.txt`.

## **STOP OBLIGATOIRE**
**N'utilise AUCUN crédit Higgsfield avant que Mathis ait vu la première image et écrit « validé »** (consigne 10).

## Étape 2 : la vidéo (seulement après « validé »)
- Higgsfield, Kling 3.0, **image vers vidéo**, image de départ = `resultats/1_image_depart.png`, 9:16, 15 s, 1080p, son activé.
- Prompt = `prompt_video_C.txt` collé tel quel. **Une seule génération, aucune reprise.** Coût attendu 37,5 crédits.
- Rapport dans `liens_videos.txt` : `TEST VERSIONC <url>`, `NOTE TEST prix`, `CREDITS <solde>`. Puis STOP.
