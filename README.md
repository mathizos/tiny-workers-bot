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

- **Fréquence** : lundi, mercredi, vendredi à 09:30 (Europe/Paris), configurable dans `config.json`.
- **GitHub Action** (`.github/workflows/autopost.yml`) : chaque dimanche soir, génère les 3 posts de la semaine, les commit dans le repo, puis les envoie à Metricool.
- **Rotation** : une idée n'est jamais réutilisée (`"used": true`), et deux posts consécutifs ne sont jamais de la même catégorie.
- **Pas d'armes** dans la banque d'idées (risque de modération Instagram).

### Visuels : image template ou Reel
Par défaut, chaque post utilise `cover.jpg` (visuel généré automatiquement) → publié en **POST**.
Pour publier un **Reel** : génère la vidéo avec ton outil IA (Kling, Veo, Runway, Sora…) à partir de `video_prompt.txt`, dépose-la sous `posts/<id>/video.mp4` avant la planification → publié en **REEL** automatiquement.

## Installation

1. Crée un repo GitHub **public** (nécessaire pour que Metricool puisse lire les images via l'URL raw) et pousse ce dossier.
2. Dans `config.json`, renseigne `account_handle` et `github_repo` (`proprietaire/nom-du-repo`).
3. Dans Metricool (offre avec accès API, Advanced ou supérieure) : récupère ton **jeton API**, ton **userId** et le **blogId** de la marque reliée au compte Instagram.
4. Dans GitHub → Settings → Secrets and variables → Actions, ajoute :
   `METRICOOL_TOKEN`, `METRICOOL_USER_ID`, `METRICOOL_BLOG_ID`.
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
Le format d'appel Metricool (`POST /api/v2/scheduler/posts`, en-tête `X-Mc-Auth`) suit l'API v2 publique ; vérifie-le dans la doc API de ton compte Metricool avant la mise en production (test `dry_run`, puis un seul post réel).
