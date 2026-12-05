# Logo / photo de profil @tinyrepairshop

Instagram affiche la photo de profil **en cercle, en 110 px** (32 px dans le fil). Le logo doit donc avoir :
- un seul sujet centré, sans texte, rien d'important près des bords ;
- les couleurs de la marque : **orange vif** (combinaisons) et **blanc** (casques), avec le **gris métal** de l'établi.

## Version de secours (Claude, vectorielle)
`logo.png` (1080 × 1080) et `logo.svg` : casque de chantier blanc et clé plate sur fond orange. Aperçu : `apercu_profil.png`.

## Version photoréaliste (Muse, Higgsfield)
Modèle d'**image** Higgsfield (pas de vidéo), format **1:1**, la meilleure résolution disponible. Génère **une image par prompt** :

**Prompt 1 — la mascotte (recommandé)**
```
Square 1:1 profile picture. Extreme macro tilt-shift photo of ONE tiny 2 cm miniature construction worker figurine, bright orange coveralls with reflective stripes, white hard hat, standing on a grey brushed-metal workbench, a small wrench resting on his shoulder, giving a thumbs-up, facing the camera, centered, framed from the knees up so he fills most of the image. Smooth blurred warm orange background, soft studio light, crisp details, high contrast. Simple centered silhouette readable as a tiny circle avatar, nothing important near the edges. No text, no logo, no watermark, no human hands.
```

**Prompt 2 — l'équipe**
```
Square 1:1 profile picture. Extreme macro tilt-shift photo of three tiny 2 cm miniature workers in bright orange coveralls and white hard hats standing proudly in a row on a grey brushed-metal workbench in front of a giant shiny steel screw, centered, the group filling the middle of the frame. Smooth blurred warm orange background, soft studio light, crisp details. Readable as a tiny circle avatar. No text, no logo, no watermark, no human hands.
```

**Prompt 3 — le casque**
```
Square 1:1 profile picture. Macro product photo of a tiny white miniature hard hat and a tiny chrome wrench lying on a grey brushed-metal workbench, centered, filling the middle of the frame, smooth blurred warm orange background, soft studio light, high contrast. No text, no logo, no watermark, no human hands.
```

**Contrôle avant de garder une image** : il faut que le sujet reste reconnaissable une fois réduit à la taille d'un ongle et recadré en cercle, qu'il n'y ait ni main ni texte, et que les couleurs soient bien orange et blanc. Si une image est ratée, relance une seule fois.

## Mise en place sur le profil
Aucune API (ni Buffer ni Instagram) ne permet de changer la photo de profil : c'est une action manuelle.
1. Muse écrit les liens des images retenues dans `liens_videos.txt` (`LOGO https://…`). Ils apparaissent dans `RAPPORT_MUSE.md`.
2. Mathis choisit (ou on garde le logo de secours).
3. Instagram → Profil → **Modifier le profil** → **Modifier la photo** → choisir l'image. Si Muse a accès au compte, il peut le faire lui-même.
