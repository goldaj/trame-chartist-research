# H1-1296 · Deux tokens choisissent entre revisite et échappée

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/switch_revisit_escape_h1_1296.py). Deux replays identiques sur 43 800 origines, 35 044 TRAIN long ; 4 949 échappées et 4 457 revisites TRAIN utilisées pour le témoin sans mémoire. La revisite concerne un niveau **atteint** par un pas, sans interpolation entre niveaux. Les règles suivent uniquement les tokens déjà terminés à t−3 h.

- **55,598 % contre CUT 55,714 %**, −0,116 point ; IC95 % apparié [−0,211;−0,019] point ; Brier pratiquement inchangé, 0,245641 contre 0,245642. **584 décisions changées (1,33 %)**.
- Échappée fixe 55,685 %, revisite fixe 55,555 %, alternance sans mémoire 55,604 %, choix aléatoire aux fréquences TRAIN 55,565 %, choix à partir du dernier token seul 55,585 %. L'échappée fixe et le témoin durée/âge (55,663 %) valent mieux que la combinaison choisie, sans battre CUT.
- 11 825 fermetures contre 11 837 en tirage sans mémoire au même rythme de règles, mais 5 563 communes sur une union de 18 099 (30,74 %). La segmentation change ; elle n'améliore pas la direction dans ce test. Pas de promotion ni de réserve.

[Métriques](metrics.json).
