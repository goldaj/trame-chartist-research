# H1-784 · HASHPLACEBO

Témoin négatif : ajouter au contexte de temps des bits arbitraires de hashes déjà visibles. Sur **10 660 heures comparables**, trois bits sur huit battent CUT en score brut et deux battent le temps seul. Le meilleur gain apparent est **+0,177 point contre CUT** et **+0,047 point contre le temps seul** ; aucune des huit variantes n'a de borne basse positive, avec ou sans correction. Ce contrôle montre l'ordre de grandeur d'un faux départ sur ce lot, pas une preuve d'indépendance universelle ni une invitation à chercher des bits rentables.

| Bit | Δ vs CUT sur support (points) | Δ vs temps seul (points) | Borne basse simultanée vs temps | Global (43 800 origines) |
|---:|---:|---:|---:|---:|
| 0 | -0,063 | -0,192 | -0,504 | 55,700 % |
| 1 | 0,177 | 0,047 | -0,304 | 55,757 % |
| 2 | -0,234 | -0,364 | -0,723 | 55,657 % |
| 3 | 0,082 | -0,047 | -0,304 | 55,734 % |
| 4 | -0,027 | -0,157 | -0,424 | 55,708 % |
| 5 | -0,010 | -0,140 | -0,401 | 55,712 % |
| 6 | -0,056 | -0,186 | -0,497 | 55,701 % |
| 7 | 0,164 | 0,034 | -0,431 | 55,755 % |

Chaque ligne utilise exactement la même horloge que H1-557 et garde CUT hors ajustement. Les 10 660 heures contiennent des fenêtres qui se chevauchent ; le bootstrap est par mois, identique pour les huit bras, seuil unilatéral corrigé sur huit. Les huit choix étaient gelés, aucun n'est candidat. Les 281 directions changées globalement par le meilleur bit brut ne sont pas un gage de valeur. Brier et corrections/dégradations dans [métriques](metrics.json).

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/hashplacebo_h1.py). Deux lectures identiques (1,14 et 0,96 s), source épinglée et mutation de bloc futur sans effet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.hashplacebo_h1 exotic784/a` puis `b`. Prédictions unitaires et données de marché privées, réserve fermée.
