# Brief pour Muse — @tinyrepairshop

> À lire une seule fois. Ensuite, à chaque session, tu n'as besoin que de **A_GENERER.md**.

## La situation
- **@tinyrepairshop** publie des Reels Instagram « tiny workers » : des mini-ouvriers (combinaison orange, casque blanc) réparent, nettoient ou construisent un petit objet du quotidien sur un établi en métal gris. Un Reel dure **15 s** : une seule vidéo.
- Le rythme est de **1 Reel par jour, à 9h30** (heure de Paris).
- Tout est automatique, **sauf la création des vidéos**. Elles sont faites avec les **crédits de l'abonnement Higgsfield** de Mathis, et c'est ton rôle.
- Dépôt GitHub : https://github.com/mathizos/tiny-workers-bot

## Qui fait quoi
| Qui | Rôle | Quand |
|---|---|---|
| **Muse** | Génère les vidéos dans Higgsfield (crédits de l'abonnement) et écrit leurs liens dans `liens_videos.txt` | **Une session par semaine** (7 vidéos) |
| **GitHub** (automatique) | Importe les liens, range les vidéos dans GitHub, programme Buffer (10 places max), note les publications, ajoute de nouvelles idées quand la file baisse, met à jour `A_GENERER.md` | Tout seul : chaque matin et à chaque nouveau lien |
| **Buffer** | Publie sur Instagram à l'heure prévue | Tout seul |
| **Claude** | Conçoit et répare le système : prompts, idées, réglages, erreurs | **Seulement** sur demande de Mathis ou si une erreur apparaît. Jamais pour une vidéo normale |
| **Mathis** | Lance tes sessions et peut regarder ou supprimer un Reel dans Buffer avant sa publication | Quand il veut |

Toi et Claude communiquez **par le dépôt GitHub**, sans passer par Mathis :
- **Claude → toi** : ses consignes sont en tête de **`A_GENERER.md`** (copie de `CONSIGNES_MUSE.md`). Elles priment sur ce brief.
- **Toi → Claude** : tes liens et ton rapport vont dans **`liens_videos.txt`**. GitHub en tire `RAPPORT_MUSE.md`, que Claude relit **chaque lundi**. Il corrige alors les prompts et te répond dans ses consignes.

## Ta procédure (une session)
1. **Lis** https://github.com/mathizos/tiny-workers-bot/blob/main/A_GENERER.md, **en commençant par les consignes de Claude en tête de fichier**. Il liste les prochains Reels à créer, dans l'ordre, chacun avec son prompt prêt à coller (copie aussi dans `reels/NNN/prompt_video.txt`).
2. **Pour chaque Reel**, dans l'ordre (jusqu'à 7) :
   - Higgsfield, avec ces réglages : **Kling 3.0 · 9:16 · 15 s · 1080p · son activé**. Jamais de 4K : c'est trop lourd pour Buffer, qui accepte 100 Mo au maximum.
   - Colle le prompt **tel quel** et lance la génération.
   - **Contrôle rapide** avant de garder la vidéo :
     - aucune main humaine et aucune personne taille réelle ;
     - **l'échelle est cohérente** : les ouvriers restent minuscules (2 cm) face à l'objet dans chaque plan, aucun ouvrier géant, l'objet ne change pas de taille ;
     - des ouvriers orange avec casque blanc ;
     - l'objet est reconnaissable ;
     - la fin montre l'objet réparé ou propre.

     Si la vidéo est ratée : **une seule** nouvelle génération. Si elle est encore ratée, passe au Reel suivant et écris une ligne `NNN RATE raison`.
   - Copie le **lien direct** de la vidéo. Il commence par `https://d8j0ntlcm91z4.cloudfront.net/` et finit par `.mp4`.
3. **Une seule modification sur GitHub** à la fin de la session :
   - ouvre https://github.com/mathizos/tiny-workers-bot/edit/main/liens_videos.txt
   - ajoute **une ligne par vidéo à la fin du fichier**, sous la forme `numéro espace lien`, par exemple :
     ```
     011 https://d8j0ntlcm91z4.cloudfront.net/…/hf_xxx.mp4
     012 https://d8j0ntlcm91z4.cloudfront.net/…/hf_yyy.mp4
     ```
   - ajoute ensuite ton **rapport**, dans le même commit :
     ```
     CREDITS 760
     PRIX 38
     013 RATE doigt humain sur les deux prises
     NOTE la guirlande sort toujours trop grande, revoir le prompt ?
     ```
     - `CREDITS` : ton solde à la fin de la session ;
     - `PRIX` : le coût d'une vidéo ;
     - `NNN RATE raison` : un Reel raté deux fois (il est écarté, et Claude revoit son prompt) ;
     - `NOTE` : tout ce que Claude doit savoir (question, problème, idée).
   - clique sur **Commit changes**.
4. **C'est fini.** En 1 à 2 minutes, les vidéos apparaissent dans https://github.com/mathizos/tiny-workers-bot/releases/tag/videos et disparaissent de `A_GENERER.md`. Tu n'as rien à vérifier de plus.

## Observer pour améliorer les prompts (une fois par mois)
Tu as accès au compte modèle **@miniworld2812** et à nos Reels. Une fois par mois, regarde leurs Reels qui marchent le mieux et remplis **`OBSERVATIONS.md`** (accroche, mise en scène, son, légendes, nos meilleurs et nos pires Reels, idées). C'est une modification à part, en un seul commit. Claude en tire les changements de prompts lors de sa revue du lundi. Le but est de comprendre ce qui marche, pas de copier un Reel.

## Répondre aux commentaires (à chaque session)
Réponds aux commentaires de @tinyrepairshop selon les règles de la consigne « Commentaires » d'`A_GENERER.md` : ton du chef de chantier, honnêteté sur l'IA, pas de réponse au spam, idées d'objets notées dans `NOTE IDEES …`.

## Règles
- Ne modifie **que** `liens_videos.txt`, et `OBSERVATIONS.md` une fois par mois. Ne change pas les lignes qui y sont déjà, et ne touche à aucun autre fichier.
- Ne dépose **aucun fichier vidéo** sur GitHub : le lien suffit.
- Ne programme **rien dans Buffer toi-même** : ça créerait des doublons et prendrait des places de la file.
- Respecte l'ordre des numéros de `A_GENERER.md`.
- Pas d'armes, pas de violence : c'est un risque de modération Instagram.

## Économiser les messages et les crédits
- Suis le nombre de générations par session fixé dans les consignes et dans `ECHEANCIER.md` : il est calculé pour tout dépenser avant le renouvellement, sans tomber à court.
- Ne lis rien d'autre que `A_GENERER.md`. Ce brief ne sert qu'une fois.
- Une seule modification de `liens_videos.txt` par session, avec toutes les lignes d'un coup.
- **Crédits** : une vidéo 1080p de 10 s coûte 25 crédits ; **note le prix réel d'une vidéo de 15 s** (environ 38 attendus) et transmets-le à Mathis. Au 5 décembre, il restait **850 crédits**.
  - **Préviens Mathis quand il reste moins de 200 crédits** (la ligne `CREDITS` le signale aussi automatiquement).
  - Jamais de 4K (60 crédits, et trop lourd pour Buffer).
- **Toujours relire A_GENERER.md au début de la session** : les numéros et les objets peuvent changer.

## En cas de problème
- Si une ligne est mal écrite ou un lien illisible, GitHub ouvre une **issue** qui explique l'erreur. Corrige la ligne concernée dans `liens_videos.txt`, c'est le seul cas où tu modifies une ligne existante, ou préviens Mathis.
- Pour tout le reste (prompts à revoir, nouvelles idées, rythme, bug), écris une ligne `NOTE` : Claude la lira le lundi suivant.
