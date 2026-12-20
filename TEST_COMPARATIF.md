# Test comparatif : prompt texte seul ou image de départ (Nano Banana) ?

**Statut : ACTIVÉ le 20 décembre** (consigne 7 de `CONSIGNES_MUSE.md`), à faire pendant la session n°2. Prompts v2 d'après l'analyse Astra.

## But
Faire **la même vidéo deux fois** avec une seule différence, pour savoir si une image de départ rend la vidéo plus fidèle et moins aléatoire :
- **Version A (texte seul)** : le prompt de `reels/020/prompt_video.txt`, comme d'habitude.
- **Version B (image de départ)** : une image du dégât générée avec Nano Banana, puis animée par Kling avec **exactement le même prompt**.

Objet du test : **la lampe de bureau (020)**. Si la fiche change après Astra, on garde l'objet et on régénère les deux prompts.

## Étapes pour Muse
1. **Version A** : Higgsfield, Kling 3.0, 9:16, 15 s, 1080p, son activé, prompt = `reels/020/prompt_video.txt`, collé tel quel. **Une seule génération**, sans reprise. Cette vidéo sert aussi de Reel 020 : donne son lien sur une ligne `020 https://…` ET sur la ligne `TEST TEXTE`.
2. **Image de départ** : dans Higgsfield, modèle d'**images Nano Banana** (Pro si disponible, sinon la version la plus récente), **9:16**, meilleure résolution, prompt = `reels/020/prompt_image.txt`. Génère **2 images** et garde la meilleure. Contrôle : le dégât se voit tout de suite, les ouvriers sont mixtes (20 à 50 ans, origines variées) et à l'échelle, aucune main, aucun texte inventé, la tête de la lampe retombe devant le bloc de bois et le jeu sous la rondelle du pivot est visible.
3. **Version B** : Kling 3.0 en **image vers vidéo**, avec l'image choisie comme **première image**, mêmes réglages que A (9:16, 15 s, 1080p, son), **même prompt que A**. **Une seule génération**.
4. **Rapport** (lignes ajoutées à `liens_videos.txt`, une par ligne) :
   ```
   TEST TEXTE https://…mp4
   TEST PHOTO https://…png
   TEST IMAGE https://…mp4
   NOTE TEST prix image : n crédits ; nombre d'images générées : n
   CREDITS <solde>
   ```
   Si l'une des deux vidéos est ratée, écris-le dans une `NOTE TEST` : ne la refais pas.

## Budget
- 2 vidéos de 15 s = 75 crédits (37,5 chacune) + 2 images (prix à noter).
- Ces 2 générations comptent dans les 5 de la session n°2.

## Grille de comparaison (notes de 0 à 10, par Mathis et Claude)
| Critère | A : texte | B : image |
|---|---|---|
| La 1re image montre bien le dégât demandé | | |
| Les outils sont corrects et adaptés à la matière | | |
| Les outils ont la bonne échelle par rapport aux ouvriers | | |
| Équipe mixte, ouvriers toujours en mouvement | | |
| Les 5 étapes de la réparation sont respectées dans l'ordre | | |
| Fin : la lampe fonctionne et on le voit | | |
| Aucun défaut (main, taille qui change, texte inventé) | | |
| **Total** | | |

Coût réel de chaque méthode (crédits) et nombre d'essais nécessaires à noter à côté.

## Décision
- B gagne d'au moins **5 points sur 70** : toutes les vidéos passent par l'image de départ, et Muse valide l'image avec Mathis avant de l'animer.
- Écart plus faible : on garde le texte seul (moins cher, plus simple).
- Ne pas conclure sur un seul test si le résultat est serré : refaire sur un 2e objet (la manette, 024).
