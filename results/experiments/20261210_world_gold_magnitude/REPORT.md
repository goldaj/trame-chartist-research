# WORLD · Exprimé en or, même un grand mouvement peut raconter une autre trajectoire

Sur **11 477 fenêtres horaires appariées**, on lit le dernier mouvement déjà connu du BTC/USDT et le même motif en BTC/PAXG. Ici PAXG est l’or négocié sur cette paire : aucune reconstitution avant sa cotation, aucun cours comblé. Les seuils sur le déplacement logarithmique du BTC sont fixes.

| Taille du dernier mouvement BTC, environ | Fenêtres | Signe différent avec PAXG frais | Mot entier différent |
|---|---:|---:|---:|
| Moins de 0,1 % | 1 748 | 36,33 % | 50,34 % |
| De 0,1 à 0,5 % | 5 262 | 11,17 % | 28,62 % |
| 0,5 % ou davantage | 4 467 | 0,83 % | 17,53 % |

Dans la troisième tranche, décaler PAXG d’une heure change tout de même 961 mots par rapport à l’or frais ; **898** gardent exactement le même signe terminal. Le dénominateur peut donc apporter une distinction de trajectoire même lorsque la lecture de la direction déjà observée ne change pas. Cela ne démontre ni indépendance du signal ni amélioration du prochain mouvement. Garder l’âge du dénominateur dans le token et conserver le témoin USD/USDT sur la même intersection.

Deux relectures identiques, aucun fit ni réserve. Reproduction : `PYTHONPATH=. python research/trame_parallel/world_gold_magnitude.py`.
