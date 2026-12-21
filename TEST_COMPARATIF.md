# Test comparatif : prompt texte seul ou image de départ (Nano Banana) ?

**Statut : RÉSULTATS REÇUS le 20 décembre (voir fin du fichier).** Activé le 20 décembre (consigne 7 de `CONSIGNES_MUSE.md`), à faire pendant la session n°2. Prompts v2 d'après l'analyse Astra.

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


## Résultats (20 décembre) — analyse de Claude sur les images extraites des 2 vidéos
- **A (texte seul)** : le 1er plan montre une télécommande à boutons, pas une lampe (confirmé par Muse) ; la lampe n'apparaît qu'à partir du plan 5, mais la fin marche (la lampe s'allume, flaque de lumière sur le bois, équipe qui lève les bras). Étapes vérin, clé, douille présentes mais l'objet change d'identité. **Non publiable.**
- **B (image de départ)** : la lampe est reconnaissable dès la 1re image, ressorts, pivot, rondelle, clés plates et équipe mixte avec bandes réfléchissantes, fidèles à la fiche. Défauts : **mains humaines taille réelle visibles** de 13 à 15 s (bug à refuser), **aucune fin** (la lampe ne s'allume jamais, on reste sur le pivot), vérin déformé, clé un peu grande. **Non publiable telle quelle.**
- **Notes estimées (/70)** : A environ 28, B environ 40. B gagne largement sur le fond (bon objet, bon décor, équipe mixte), A seul réussit la fin.
- **Décision provisoire** : l'image de départ règle le plus gros problème (objet reconnaissable), donc on la garde. Reste à régler la fin et les mains : prompt B plus court sur les plans 2 à 5 pour laisser 3 s à l'allumage, et si Higgsfield le permet, une **image de fin** (lampe allumée) en plus de l'image de départ. Un second test sur la manette 024 reste à faire avant de généraliser.
- Crédits après le test : 321 (les 2 images ont coûté 2 crédits).

## Test plan par plan sur la lampe (20-21 décembre) — résultat de Claude
Coût réel 25 crédits (5 images dont une reprise, 2 clips de 3 s à 7,5). Solde : 296.
- **Défaut visible dès la 1re image : réussi** (tête affaissée sur le bloc, ressort cassé qui pend), conservé pendant tout le clip plan 1.
- **Taille des ouvriers : réussi** (5 à 6 ouvriers de même taille sur le même plan que la lampe, pièce de monnaie sur l'image de référence). Référence équipe à 5 ouvriers au lieu de 6.
- **Fin : réussie.** Avec image de départ + image de fin Kling, la lampe s'allume à 1,5 s et la tête tient. Mais les ouvriers ne lèvent pas les bras.
- **À corriger : ouvriers trop petits dans le cadre** (lampe très grande, équipe sur le socle), gestes peu lisibles, rythme encore calme, mixité peu visible à cette échelle.
- **Méthode retenue : une image + un clip par plan, image de fin pour le dernier plan.** Cadrer plus serré sur les ouvriers pour la suite.
- Casque 021, 6 clips assemblés (14,7 s, x1,25) : fidèles aux images, rythme vif, fin LED après les ouvriers ; défauts : clip 3 pad en double en fin de plan, clip 4 le pad neuf n'atteint pas la coque, clip 2 le pad ne se détache pas vraiment. Coût 45 crédits, solde 251.
