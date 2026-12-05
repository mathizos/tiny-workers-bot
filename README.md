# Tiny Workers Bot 👷🔧

Publication automatique de Reels Instagram « tiny workers » (mini-ouvriers qui réparent, nettoient, construisent, sauvent ou transforment un objet du quotidien).

## Répartition des rôles
- **Muse** génère les vidéos (crédits de l'abonnement Higgsfield) à partir de **`A_GENERER.md`** et écrit leurs liens dans **`liens_videos.txt`** — voir **[MUSE.md](MUSE.md)**.
- **Reels de 15 s** = une vidéo Kling 3.0 (prompt dans `reels/NNN/prompt_video.txt` et `A_GENERER.md`). `archiver.py` sait aussi coller deux morceaux (`NNNA`/`NNNB`) si besoin. Objets limités à ce qui tient sur un établi, règles d'échelle strictes dans les prompts.
- **Claude ↔ Muse, sans intermédiaire** : Claude écrit `CONSIGNES_MUSE.md` (recopié en tête d'`A_GENERER.md`) ; Muse répond par des lignes `CREDITS` / `PRIX` / `NNN RATE` / `NOTE` dans `liens_videos.txt`, résumées dans `RAPPORT_MUSE.md`. Une tâche Claude planifiée relit ce rapport chaque lundi soir.
- **Rythme et crédits** : voir `ECHEANCIER.md` ; périodes réglées dans `config.json` → `rythme`.
- **GitHub Actions** fait tout le reste automatiquement.
- **Claude** n'intervient que pour faire évoluer ou réparer le système.

## Les 3 maillons
1. **La file** : `reels/NNN/` (légende, couverture, prompt vidéo). La vidéo est générée par **Higgsfield (Kling 3.0 Pro)** juste avant l'envoi à Buffer — ou déposée à la main en `video.mp4`.
2. **GitHub Actions** (`.github/workflows/publier.yml`), chaque jour : envoie les Reels suivants à Buffer.
3. **Buffer** publie sur Instagram à l'heure prévue (en Reel, partagé dans le fil).

## La règle des 10 places (offre gratuite Buffer)
Chaque jour, `scripts/publier.py` :
1. demande à Buffer combien de publications sont programmées ;
2. note dans `planning.json` celles publiées (avec le lien Instagram) ou en erreur ;
3. s'il reste des places, programme les Reels suivants de la file, au créneau qui suit le dernier programmé ;
4. vérifie d'abord qu'un Reel n'est pas déjà dans Buffer (aucun doublon).

Rythme : **1 Reel/jour à 09:30 (Europe/Paris)** → Buffer a jusqu'à 10 jours d'avance.
Quand la file est vide, rien ne se passe : il suffit d'ajouter des Reels.

La vidéo est **envoyée directement à Buffer** (son service d'upload) : pas d'hébergeur externe, le dépôt peut être **privé**.

## Format d'un Reel
```
reels/001/
  meta.json         légende, hashtags, objet, couverture_ms (instant de la couverture), ordre
  prompt_video.txt  prompt plan par plan pour le générateur vidéo IA
  video.mp4         à déposer : 1080×1920 (9:16), ~15 s, son intégré
```
Légende (format du Reel de référence) :
```
✏️ BROKEN PENCIL… TINY WORKERS TO THE RESCUE! 🔧
#TinyWorkers #BrokenPencil #PencilRepair #MiniatureRepair #TinyRepairShop
```
⚠️ La musique de la bibliothèque Instagram n'est pas disponible via Buffer : le son doit être **dans la vidéo** (libre de droits) ou absent.

## Vidéo fournie par lien
Une vidéo générée à la main (site Higgsfield, Muse…) peut être donnée par son **lien direct** au lieu d'être déposée :
`python scripts/ajouter_video.py 002 "https://…/video.mp4"` (ou ajouter `"video_url"` dans `reels/002/meta.json`).
Dès que le lien est ajouté, le workflow télécharge la vidéo et la **range dans GitHub**.

## Où sont les vidéos ?
Dans la **Release GitHub « videos »** du dépôt (onglet Releases), une par Reel : `reel-NNN.mp4`.
Elles n'alourdissent pas le dépôt (les Releases acceptent jusqu'à 2 Go par fichier). `meta.json` garde le lien (`video_github`),
et c'est cette copie permanente que le système envoie à Buffer, même si le lien d'origine a expiré.

## planning.json
Un statut par Reel : `attente_video` → `en_file` (vidéo présente) → `programme` → `publie` (avec `lien_instagram`) ou `erreur` (avec le message).
Pour relancer un Reel en erreur après correction : remets son statut à `en_file`.

## Vidéos (Higgsfield)
- Modèle `kling-video/v3.0/pro/text-to-video` (Kling 3.0 Pro) : 9:16, 10 s, 1080p, son, plusieurs plans — ≈1,44 $ par Reel. Mode `prix` pour comparer les modèles (`config.json` → `video`).
- `video.actif: false` tant que la vidéo test n'est pas validée. Ensuite `true` : chaque place libre dans Buffer déclenche une génération.
- Chaque vidéo est rangée dans la **Release « videos »** (pas dans les fichiers du dépôt, trop lourdes) puis envoyée à Buffer. Tu les vois dans la file Buffer jusqu'à 3 jours avant publication et peux en supprimer une.
- Le `request_id` est noté dans `meta.json` : une génération coupée reprend sans être payée deux fois.
- Secret : `HIGGSFIELD_KEY` (la clé complète copiée dans Higgsfield).

## Lancer à la main (Actions → « Publier les Reels » → Run workflow)
- `essai` : lit Buffer, n'envoie rien.
- `test-video` : génère 1 vidéo, téléchargeable en bas de la page de l'exécution (« Artifacts »). Rien vers Buffer.
- `reel` : fonctionnement normal (c'est ce que fait la tâche quotidienne).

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
   - `HIGGSFIELD_KEY` : clé API Higgsfield (console.higgsfield.ai → API Keys)
4. Actions → « Publier les Reels » → *Run workflow* avec `essai = 1`, puis `essai = 0` avec un seul Reel prêt.

En cas d'échec, le workflow échoue (e-mail de GitHub) et ouvre une issue avec le détail.

## Réglages (`config.json`)
`heures`, `jours`, `fuseau`, `places_buffer` (10), `couverture_ms`, `contenu_ia` (mention « généré par IA »), hashtags.
