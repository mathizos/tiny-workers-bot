# Test 6 plans de la lampe : IMAGES SEULEMENT, 0 crédit Higgsfield

Les images se font **hors Higgsfield** (Gemini avec Nano Banana, ou ChatGPT images) avec les 2 images de référence : `REF.png` (équipe) et `DEFAUT.png` (lampe). Rien n'est envoyé à Muse tant que Mathis n'a pas validé les 6 images.

1. Joins les 2 références à chaque demande, colle le fichier `.txt`.
2. Image 6 : demande-la en **édition de l'image 5** validée.
3. Contrôle : défaut visible (image 1), ouvriers de même taille et bien visibles, lampe identique d'une image à l'autre, aucun texte, aucune main.
4. Plus tard seulement (après validation), Muse en fera les clips : 5 clips de 3 s (image de départ = image N) et le plan 6 avec image de fin (départ = image 5, fin = image 6) : ~45 crédits.

## Si Muse fait les images avec ChatGPT (0 crédit Higgsfield)
- Utilise la conversation ChatGPT **« Analyse des écouteurs »** : elle connaît déjà nos attentes graphiques (équipe, échelle, style). Fais les 6 images dans cette même conversation.
- Joins `REF.png` et `DEFAUT.png`, colle chaque prompt tel quel, l'image 6 est une édition de l'image 5.
- Enregistre les images dans `tests/lampe_6_plans/resultats/` (1_plan1_defaut.png, …), commit et push. Aucune vidéo, aucun crédit Higgsfield, puis STOP : attends « validé » de Mathis.
