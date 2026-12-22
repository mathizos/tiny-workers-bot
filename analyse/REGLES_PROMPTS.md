# Règles de prompt (leçons des 21-22 décembre 2026)

Pourquoi les premières vidéos (001 à 011) étaient meilleures que nos prompts ultra détaillés :
- Prompts courts et simples : « une foule de mini-ouvriers », plans larges, chantier complet (grue, projecteurs, échelles). Kling gère bien les scènes larges avec beaucoup d'ouvriers.
- Nos prompts trop précis (gros plans sur un outil, un geste, une pièce) poussent Kling à inventer : mains humaines, outils géants (pistolet à peinture de la version C du ukulélé), objets qui entrent depuis l'extérieur du cadre.

Règles v3 (déjà dans `scripts/preparer.py`) :
1. 8 à 12 ouvriers par plan, sur plusieurs niveaux (échelles, échafaudage, chariots), équipe mixte 20-50 ans.
2. Plans larges ou moyens : on voit les ouvriers de la tête aux pieds et l'outil dans leurs propres mains. Pas de macro sur un outil.
3. Outils petits, à la main d'un ouvrier de 2 cm. Éviter les outils qui existent en grande taille avec poignée (pistolet à peinture, aérographe) : préférer pinceau, rouleau, chiffon.
4. Interdits formulés en négatif court : mains humaines, outil ou objet grandeur nature qui entre dans le cadre.
5. Le défaut est visible dès la 1re image ; la pièce neuve est montrée avant la pose ; l'objet fonctionne à la fin.
6. Prompt de 2 500 caractères maximum.
7. Version « image de départ + prompt » : l'image n'est qu'un guide ; décrire 6 actions enchaînées dans une seule prise, pas six plans.
