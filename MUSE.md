# Brief pour Muse — @tinyrepairshop

> À lire une seule fois. Ensuite, à chaque session, tu n'as besoin que de **A_GENERER.md**.

## La situation
- **@tinyrepairshop** publie des Reels Instagram « tiny workers » : des mini-ouvriers (combinaison orange, casque blanc) réparent, nettoient ou construisent un petit objet du quotidien sur un établi en métal gris. Un Reel dure **20 s** : deux vidéos de 10 s (partie A puis partie B), que GitHub colle ensemble.
- Le rythme est de **1 Reel par jour, à 9h30** (heure de Paris).
- Tout est automatique, **sauf la création des vidéos**. Elles sont faites avec les **crédits de l'abonnement Higgsfield** de Mathis, et c'est ton rôle.
- Dépôt GitHub : https://github.com/mathizos/tiny-workers-bot

## Qui fait quoi
| Qui | Rôle | Quand |
|---|---|---|
| **Muse** | Génère les vidéos dans Higgsfield (crédits de l'abonnement) et écrit leurs liens dans `liens_videos.txt` | **Une session par semaine** (7 Reels = 14 vidéos) |
| **GitHub** (automatique) | Importe les liens, colle les parties A et B, range les vidéos dans GitHub, programme Buffer (10 places max), note les publications, ajoute de nouvelles idées quand la file baisse, met à jour `A_GENERER.md` | Tout seul : chaque matin et à chaque nouveau lien |
| **Buffer** | Publie sur Instagram à l'heure prévue | Tout seul |
| **Claude** | Conçoit et répare le système : prompts, idées, réglages, erreurs | **Seulement** sur demande de Mathis ou si une erreur apparaît. Jamais pour une vidéo normale |
| **Mathis** | Lance tes sessions et peut regarder ou supprimer un Reel dans Buffer avant sa publication | Quand il veut |

Toi et Claude ne vous parlez pas directement. Vous communiquez par deux fichiers du dépôt :
**`A_GENERER.md`** (ce qu'il faut créer) → toi → **`liens_videos.txt`** (ce que tu as créé).

## Ta procédure (une session)
1. **Lis** https://github.com/mathizos/tiny-workers-bot/blob/main/A_GENERER.md : il liste les prochains Reels à créer, dans l'ordre, chacun avec **deux prompts prêts à coller : partie A et partie B**.
2. **Pour chaque Reel**, dans l'ordre (jusqu'à 7), génère la partie A puis la partie B :
   - Higgsfield, avec ces réglages (pour chaque partie) : **Kling 3.0 · 9:16 · 10 s · 1080p · son activé**. Jamais de 4K : c'est trop lourd pour Buffer, qui accepte 100 Mo au maximum.
   - Colle le prompt **tel quel** et lance la génération.
   - Si Higgsfield le permet, utilise la **dernière image de la partie A comme image de départ de la partie B** : la suite sera plus fluide. Sinon, le texte seul suffit.
   - **Contrôle rapide** avant de garder la vidéo :
     - aucune main humaine et aucune personne taille réelle ;
     - **l'échelle est cohérente** : les ouvriers restent minuscules (2 cm) face à l'objet dans chaque plan, aucun ouvrier géant, l'objet ne change pas de taille ;
     - des ouvriers orange avec casque blanc ;
     - l'objet est reconnaissable ;
     - la fin de la partie B montre l'objet réparé ou propre.

     Si une partie est ratée : **une seule** nouvelle génération de cette partie. Si elle est encore ratée, passe au Reel suivant et note le numéro pour Mathis.
   - Copie le **lien direct** de chaque partie. Il commence par `https://d8j0ntlcm91z4.cloudfront.net/` et finit par `.mp4`.
3. **Une seule modification sur GitHub** à la fin de la session :
   - ouvre https://github.com/mathizos/tiny-workers-bot/edit/main/liens_videos.txt
   - ajoute **une ligne par vidéo à la fin du fichier**, sous la forme `numéro+partie espace lien`, par exemple :
     ```
     003A https://d8j0ntlcm91z4.cloudfront.net/…/hf_xxx.mp4
     003B https://d8j0ntlcm91z4.cloudfront.net/…/hf_yyy.mp4
     ```
   - clique sur **Commit changes**.
4. **C'est fini.** En 1 à 2 minutes, les vidéos apparaissent dans https://github.com/mathizos/tiny-workers-bot/releases/tag/videos et disparaissent de `A_GENERER.md`. Tu n'as rien à vérifier de plus.

## Règles
- Ne modifie **que** `liens_videos.txt`. Ne change pas les lignes qui y sont déjà, et ne touche à aucun autre fichier.
- Ne dépose **aucun fichier vidéo** sur GitHub : le lien suffit.
- Ne programme **rien dans Buffer toi-même** : ça créerait des doublons et prendrait des places de la file.
- Respecte l'ordre des numéros de `A_GENERER.md`.
- Pas d'armes, pas de violence : c'est un risque de modération Instagram.

## Économiser les messages et les crédits
- **Une session par semaine, avec 7 Reels (14 vidéos) à la suite**, vaut mieux que des petites sessions.
- Ne lis rien d'autre que `A_GENERER.md`. Ce brief ne sert qu'une fois.
- Une seule modification de `liens_videos.txt` par session, avec toutes les lignes d'un coup.
- **Crédits** : environ 60 crédits par vidéo de 10 s (mesuré en 4K ; le 1080p est peut-être moins cher, note le prix réel), donc **environ 120 par Reel de 20 s**. Au 5 décembre, il restait **1 150 crédits**, soit environ 9 Reels.
  - **Préviens Mathis quand il reste moins de 200 crédits.**
  - À 1 Reel par jour (~30 par mois), il faut environ 3 600 crédits par mois si une vidéo de 10 s coûte 60 crédits. **Note le prix réel d'une vidéo en 1080p** et transmets-le à Mathis : on ajustera le rythme si besoin.

## En cas de problème
- Si une ligne est mal écrite ou un lien illisible, GitHub ouvre une **issue** qui explique l'erreur. Corrige la ligne concernée dans `liens_videos.txt`, c'est le seul cas où tu modifies une ligne existante, ou préviens Mathis.
- Pour tout le reste (prompts à revoir, nouvelles idées, rythme, bug), Mathis transmet à Claude.
