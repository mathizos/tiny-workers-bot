# Tiny Workers Bot 👷🔧

Génère et planifie automatiquement des posts Instagram « tiny workers » (mini-ouvriers qui réparent, nettoient, construisent, sauvent ou transforment un objet du quotidien), via **Metricool**, avec **ce repo GitHub comme base de données**.

## Format (calqué sur le Reel de référence « Broken Pencil »)
```
✏️ BROKEN PENCIL… TINY WORKERS TO THE RESCUE! 🔧
#TinyWorkers #BrokenPencil #PencilRepair #MiniatureRepair #AIminiWorld
```
Vidéo : 10 s, 9:16, 24 fps, son original continu. Mini-ouvriers en combinaison orange et casque blanc sur un établi en métal gris : objet cassé → installation du chantier (grue, projecteurs) → meuleuses/étincelles → ponçage → remontage → objet restauré. Voir `assets/example-video-prompt.txt`.

## Fonctionnement

```
data/ideas.json ──► scripts/generate.py ──► posts/<date-objet>/ ──► scripts/schedule.py ──► Metricool ──► Instagram
   (69 idées)        légende + hashtags       cover.jpg               API scheduler
                     prompt vidéo IA          caption.txt
                     visuel template          video_prompt.txt
                                              [video.mp4 optionnel]
data/posts.json  ◄── historique + statut (pending → scheduled)
```

- **Fréquence** : 3 posts/jour (09:30, 13:00, 18:30 Europe/Paris) — `publish_times` dans `config.json`.
- **GitHub Action** (`.github/workflows/autopost.yml`) : chaque matin, complète la base pour avoir 9 posts à venir, les commit, puis recharge la file du planificateur.
- **File glissante** : jamais plus de `max_queue` (9) posts en attente côté planificateur → compatible Buffer gratuit (10 posts max en file par canal).
- **Planificateur** : `"scheduler": "buffer"` ou `"metricool"` dans `config.json`.
- **Rotation** : une idée n'est jamais réutilisée (`"used": true`), et deux posts consécutifs ne sont jamais de la même catégorie.
- **Pas d'armes** dans la banque d'idées (risque de modération Instagram).

### Visuels : image template ou Reel
Par défaut, chaque post utilise `cover.jpg` (visuel généré automatiquement) → publié en **POST**.
Pour publier un **Reel** : génère la vidéo avec ton outil IA (Kling, Veo, Runway, Sora…) à partir de `video_prompt.txt`, dépose-la sous `posts/<id>/video.mp4` avant la planification → publié en **REEL** automatiquement.

## Installation

1. Crée un repo GitHub **public** (nécessaire pour que Metricool puisse lire les images via l'URL raw) et pousse ce dossier.
2. Dans `config.json`, renseigne `account_handle` et `github_repo` (`proprietaire/nom-du-repo`).
3. **Buffer** (par défaut) : relie le compte Instagram (professionnel) à Buffer, crée une clé API (publish.buffer.com → Settings → API), récupère l'id du canal Instagram. Secrets GitHub : `BUFFER_TOKEN`, `BUFFER_CHANNEL_ID`.
   **Metricool** (alternative, API = offre Advanced) : secrets `METRICOOL_TOKEN`, `METRICOOL_USER_ID`, `METRICOOL_BLOG_ID`, et `"scheduler": "metricool"`.
4. Ajoute les secrets dans GitHub → Settings → Secrets and variables → Actions.
5. Onglet **Actions** → « Tiny Workers autopost » → *Run workflow* avec `dry_run = 1` pour un premier test sans envoi.

## En local

```bash
pip install -r requirements.txt
python scripts/generate.py --count 3              # génère 3 posts
DRY_RUN=1 python scripts/schedule.py              # aperçu des requêtes Metricool
```

## Ajouter des idées
Ajoute des entrées dans `data/ideas.json` :
```json
{"object": "Espresso Machine", "category": "kitchen", "mode": "repair", "tags": ["Espresso", "Barista"]}
```
Modes : `repair`, `cleaning`, `build`, `rescue`, `transformation`.

## ⚠️ À vérifier
Les formats d'appel Buffer (GraphQL `createPost`, mode `customScheduled`) et Metricool (`POST /api/v2/scheduler/posts`) ont été écrits sans accès à leur doc : teste en `dry_run`, puis avec un seul post réel avant de laisser tourner.
