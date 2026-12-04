# Tiny Workers Bot 👷🔧

Publication automatique de Reels Instagram « tiny workers » (mini-ouvriers qui réparent, nettoient, construisent, sauvent ou transforment un objet du quotidien).

## Les 3 maillons
1. **Claude remplit la file** : `reels/NNN/` (légende, couverture, prompt vidéo) + la vidéo `video.mp4`.
2. **GitHub Actions** (`.github/workflows/publier.yml`), chaque jour : envoie les Reels suivants à Buffer.
3. **Buffer** publie sur Instagram à l'heure prévue (en Reel, partagé dans le fil).

## La règle des 10 places (offre gratuite Buffer)
Chaque jour, `scripts/publier.py` :
1. demande à Buffer combien de publications sont programmées ;
2. note dans `planning.json` celles publiées (avec le lien Instagram) ou en erreur ;
3. s'il reste des places, programme les Reels suivants de la file, au créneau qui suit le dernier programmé ;
4. vérifie d'abord qu'un Reel n'est pas déjà dans Buffer (aucun doublon).

Rythme : **3 Reels/jour à 09:30, 13:00 et 18:30 (Europe/Paris)** → Buffer a toujours ~3 jours d'avance.
Quand la file est vide, rien ne se passe : il suffit d'ajouter des Reels.

La vidéo est **envoyée directement à Buffer** (son service d'upload) : pas d'hébergeur externe, le dépôt peut être **privé**.

## Format d'un Reel
```
reels/001/
  meta.json         légende, hashtags, objet, couverture_ms (instant de la couverture), ordre
  prompt_video.txt  prompt plan par plan pour le générateur vidéo IA
  video.mp4         à déposer : 1080×1920 (9:16), ~10 s, son intégré
```
Légende (format du Reel de référence) :
```
✏️ BROKEN PENCIL… TINY WORKERS TO THE RESCUE! 🔧
#TinyWorkers #BrokenPencil #PencilRepair #MiniatureRepair #TinyRepairShop
```
⚠️ La musique de la bibliothèque Instagram n'est pas disponible via Buffer : le son doit être **dans la vidéo** (libre de droits) ou absent.

## planning.json
Un statut par Reel : `attente_video` → `en_file` (vidéo présente) → `programme` → `publie` (avec `lien_instagram`) ou `erreur` (avec le message).
Pour relancer un Reel en erreur après correction : remets son statut à `en_file`.

## Commandes
```bash
python scripts/preparer.py --nombre 10     # ajoute 10 Reels à la file (idées de data/ideas.json)
ESSAI=1 python scripts/publier.py          # mode essai : n'envoie rien
```
Aucune dépendance : Python 3.10+ seul.

## Installation (une seule fois)
1. Compte Instagram **professionnel ou créateur**, connecté dans Buffer.
2. Clé d'API Buffer (publish.buffer.com → Settings → API) avec `account:read`, `posts:read`, `posts:write`, `assets:read`, `assets:write`.
3. Secrets GitHub (Settings → Secrets and variables → Actions) :
   - `BUFFER_TOKEN` : la clé d'API (obligatoire)
   - `BUFFER_CHANNEL_ID` : seulement si plusieurs comptes Instagram dans Buffer (sinon détecté automatiquement)
4. Actions → « Publier les Reels » → *Run workflow* avec `essai = 1`, puis `essai = 0` avec un seul Reel prêt.

En cas d'échec, le workflow échoue (e-mail de GitHub) et ouvre une issue avec le détail.

## Réglages (`config.json`)
`heures`, `jours`, `fuseau`, `places_buffer` (10), `couverture_ms`, `contenu_ia` (mention « généré par IA »), hashtags.
