# Test « un plan = une image + un clip » sur la lampe 020 (petit test, ~25 crédits)

But : vérifier que (1) le défaut est visible dès la 1re image, (2) tous les ouvriers ont la même taille, (3) la fin allume la lampe, (4) le rythme est vif. On ne teste que les plans 1 et 6, en clips de 3 s.
Colle chaque fichier `.txt` tel quel, sans rien changer.

**STOP après les images 1 à 4 : ne lance AUCUN clip avant que Mathis ait validé les images (voir consigne 10).**

## Étapes
1. **Image 1** (`1_image_reference_equipe.txt`) : Nano Banana (Pro si possible), 9:16. Contrôle : 6 ouvriers de même taille, hommes et femmes, origines variées, pièce posée à côté. **1 seule reprise permise.** → `TEST REF <url>`
2. **Image 2** (`2_image_defaut_plan1.txt`) : même modèle, 9:16, avec l'image 1 en **image de référence** si Higgsfield le permet (sinon sans). Contrôle : la tête de la lampe est **affaissée sur le bloc de bois** et **un ressort cassé pend**, visibles au premier coup d'œil ; ouvriers de même taille. Jusqu'à 2 essais. → `TEST DEFAUT <url>`
3. **Image 3** (`3_image_lampe_reparee_eteinte.txt`) : édition de l'image 2 (même cadre), lampe réparée et éteinte. → `TEST REPARE <url>`
4. **Image 4** (`4_image_lampe_allumee.txt`) : édition de l'image 3, lampe allumée. → `TEST FIN <url>`
5. **Clip plan 1** (`5_clip_plan1_3s.txt`) : Kling 3.0, **image vers vidéo**, **3 s** (ou la durée minimale proposée), 9:16, 1080p, son activé, image de départ = image 2. **1 génération, 1 reprise permise.** → `TEST PLAN1 <url>`
6. **Clip plan 6** (`6_clip_plan6_3s.txt`) : même réglages, image de départ = image 3 et, si Higgsfield propose une **image de fin**, image de fin = image 4 (sinon, départ seul). **1 génération, 1 reprise permise.** → `TEST PLAN6 <url>`

## Budget et rapport
- Plafond : **40 crédits** au total, images comprises. Note le prix réel dans `NOTE TEST prix : images n, clip 3 s m`.
- Écris aussi `NOTE TEST` : le mode image de fin existe-t-il ? la référence d'image a-t-elle été acceptée ? durée minimale d'un clip Kling ?
- Termine par `CREDITS <solde>`. Ne génère **aucune autre vidéo**. Ne touche pas au Reel 020 (ligne neutralisée).
