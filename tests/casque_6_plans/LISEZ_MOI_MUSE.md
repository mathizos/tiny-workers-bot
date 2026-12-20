# TEST DE LA CHAÎNE AUTOMATIQUE : Claude → GitHub → Muse → ChatGPT Astra → Muse → GitHub → Claude

**Objet : casque audio (Reel 021). 6 images. 0 crédit Higgsfield, AUCUNE vidéo.**
Ce test sert à vérifier que la chaîne fonctionne sans que Mathis copie quoi que ce soit.

## Ce que tu fais, Muse
1. Lis les 6 fichiers `1_… à 6_….txt` de ce dossier et l'image de référence `REF.png` (équipe).
2. Ouvre ChatGPT **« Analyse des écouteurs »** (la conversation d'Astra qui connaît nos attentes graphiques). Si l'accès est impossible, écris une ligne `NOTE TEST CHAINE ECHEC étape ChatGPT : <raison précise>` dans `liens_videos.txt` et arrête-toi.
3. Génère les 6 images **dans l'ordre** avec ChatGPT (images), en joignant `REF.png` à chaque demande, et **à partir de l'image 2, joins aussi l'image 1 générée** (pour garder le même casque). Colle chaque prompt **tel quel** (l'image 6 est une édition de l'image 5).
4. Enregistre les images dans `resultats/` sous le nom des fichiers (`1_plan1_defaut.png`, `2_plan2_decollage.png`, `3_plan3_coussin_neuf.png`, `4_plan4_colle.png`, `5_plan5_pressage.png`, `6_plan6_led_fin.png`), puis commit et push.
5. Écris dans `liens_videos.txt` : `NOTE TEST CHAINE OK 6 images, <durée totale>, <problèmes rencontrés>` ou `NOTE TEST CHAINE ECHEC étape <n> : <raison>`.
6. **N'utilise aucun crédit Higgsfield, ne génère aucune vidéo, puis ARRÊTE-TOI.** Claude lit le dépôt et analyse les images.
