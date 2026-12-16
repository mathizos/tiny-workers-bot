# Échéancier crédits ↔ posts

**Hypothèses** : une vidéo Kling 3.0 de 15 s en 1080p coûte **37,5 crédits** (mesuré par Muse le 5 déc.). Une vidéo de 10 s coûte 25 crédits. On compte environ **1,3 génération par vidéo gardée** depuis la correction des prompts (à ajuster selon les rapports de Muse). L'abonnement donne **1 200 crédits** à chaque renouvellement ; date supposée **le 4 de chaque mois**, à confirmer par Muse avec une ligne `NOTE RENOUVELLEMENT jj/mm`. Les crédits non utilisés sont perdus au renouvellement.

**Règle anti-gaspillage** : la dernière session avant le renouvellement dépense **tous** les crédits restants en vidéos d'avance (le stock). Si le reste ne suffit pas pour 15 s, Muse fait une vidéo de 10 s (25 crédits). Rien n'est perdu : le stock est rangé dans GitHub et publié le mois suivant.

## Cycle 1 — du 6 décembre au 3 janvier (400 crédits restants)
Rythme : **4 posts par semaine**, lundi, mercredi, vendredi et dimanche à 9h30, soit **17 posts**.

| Quoi | Vidéos |
|---|---|
| Déjà prêtes (001, 003, 005-009, 011, 015-017) | 11 |
| Session Muse n°2, **au plus tard le dim. 20 déc.** (prévue le 13, en retard) : 5 générations (~190 crédits) | ~4 |
| Session Muse n°3, **dim. 27 déc.** : tout le reste (~210 crédits : 5 × 15 s + 1 × 10 s) | ~4 |
| **Total** | **~19 pour 17 créneaux** (2 d'avance) |

Calendrier : 6, 7, 9, 11, 13, 14, 16, 18, 20, 21, 23, 25, 27, 28, 30 déc., 1er et 3 janv.

## Cycle 2 et suivants — à partir du 4 janvier (1 200 crédits)
Rythme : **5 posts par semaine**, lundi, mardi, jeudi, vendredi et dimanche à 9h30, soit **~22 posts par mois**.
1 200 ÷ 37,5 = **32 générations**, soit ~24 vidéos gardées. Les 2 vidéos d'avance du cycle 1 absorbent un mois avec beaucoup de reprises.
- Une session Muse **chaque lundi** : **8 générations** (300 crédits) ; en janvier : **4, 11, 18 et 25 janv.** ;
- la 4e session (25 janv.), la dernière avant le renouvellement du 4 févr., dépense tout le reste ;
- la session du 4 janv. tombe le jour du renouvellement : elle évite un trou, car le stock du cycle 1 ne couvre que 2 publications.

## Ajustements
Claude revoit l'échéancier à chaque revue du lundi, avec les lignes `CREDITS` et `PRIX` de Muse :
- si les reprises dépassent 1,5 génération par vidéo, le rythme passe à 4 par semaine ;
- si le stock dépasse 6 vidéos, il passe à 6 par semaine.

Le rythme se règle dans `config.json` → `rythme`. Quand on le change, le robot replace tout seul les posts déjà dans Buffer sur les nouveaux créneaux.
