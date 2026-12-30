# Transport H+1 natif des excursions contiguës

**Conclusion : aucune promotion.** Les ordres et amplitudes contigus n'ont pas ajouté une direction robuste sur la grille native H1. [Protocole avant calcul](PREREGISTRATION.md). Réserve 2022–2026 fermée.

## Méthode et contrôles
Même BTC Kraken H1 natif que le parent impact; 16 empreintes SHA-256, 4 215 heures TRAIN, 4 416 CAL, deux fenêtres MONITOR de 1 335 heures. Pas de raccord entre segments. Les huit retours ppm sont clôturés au moment de la décision, signe exact conservé même si l'arrondi est inférieur à un ppm. Les excursions maximales positives et négatives contiguës donnent le rapport EXC (tiers), LEN (comparaison des longueurs), ORDER (comparaison des derniers indices) ou JOINT rapport×ordre, tous joints au signe courant. BAG ignore la contiguïté, ROT déplace cycliquement le premier retour en fin, REV inverse les huit retours pour comparer leur ordre. Le retard prend les huit retours se terminant à t−7. Les tables lissées sont ajustées sur TRAIN et exigent cinq exemples de chaque classe pour la cellule; sinon LAST. CAL sert uniquement à évaluer le support du plafond dual. Les plafonds lisent les réponses, ne les anticipent pas.

4/4 BA des parentales LAST, COUNT8 vérifiées. 20 nouveaux scores, 24 replays/évaluations au total. 6 561 mots synthétiques, accord des maxima brute/linéaire, inversion et échelle, 364 préfixes. Deux exécutions identiques (2,684 s et 2,486 s), SHA-256 765a4c197dd640e719e25e697343403c88ab722504981cfab9fce05d57c0e7cc du JSON script. Le JSON publié contient les mêmes agrégats, pas de série brute. Bornes bootstrap circulaires par bloc de 24 h, 1000 tirages. Le code donne les quatre répertoires attendus via la fonction read et les empreintes des fichiers.

| Fenêtre | Modèle | BA (%) | b LAST (pp) | b COUNT8 (pp) | R/D | Support dual | Oracle dual (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — | — |
| 2019AugSep | EXC | 54,954 | 0,000 | -0,632 | 0/0 | 1335/1335 | 54,954 |
| 2019AugSep | LEN | 54,954 | 0,000 | -0,632 | 0/0 | 1333/1335 | 56,069 |
| 2019AugSep | ORDER | 54,954 | 0,000 | -0,632 | 0/0 | 1333/1335 | 54,954 |
| 2019AugSep | JOINT | 54,425 | -1,945 | -2,236 | 64/71 | 1333/1335 | 55,646 |
| 2019AugSep | BAG | 54,954 | 0,000 | -0,632 | 0/0 | 1335/1335 | 54,964 |
| 2019AugSep | ROT | 54,954 | 0,000 | -0,632 | 0/0 | 1335/1335 | 54,954 |
| 2019AugSep | REV | 54,954 | 0,000 | -0,632 | 0/0 | 1333/1335 | 54,954 |
| 2019AugSep | JOINT-REV | 54,954 | 0,000 | -0,632 | 0/0 | 1333/1335 | 55,279 |
| 2019AugSep | EXC-LAG7 | 54,954 | 0,000 | -0,632 | 0/0 | 1335/1335 | 54,954 |
| 2019AugSep | ORDER-LAG7 | 54,954 | 0,000 | -0,632 | 0/0 | 1333/1335 | 54,954 |
| 2019NovDec | LAST | 57,019 | — | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — | — |
| 2019NovDec | EXC | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 58,213 |
| 2019NovDec | LEN | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | ORDER | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | JOINT | 57,592 | -0,606 | -0,646 | 74/67 | 1335/1335 | 58,213 |
| 2019NovDec | BAG | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,610 |
| 2019NovDec | ROT | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,996 |
| 2019NovDec | REV | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | JOINT-REV | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 58,213 |
| 2019NovDec | EXC-LAG7 | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | ORDER-LAG7 | 57,019 | 0,000 | -0,157 | 0/0 | 1335/1335 | 57,019 |

## Diagnostic

- ORDER : 878/893 codes distincts d'EXC, même alphabet, 1333/1335 puis 1335/1335 support dual. **Aucune décision différente de LAST.** Les ordres inversés et retardés, les longueurs et BAG répliquent eux aussi LAST sur les deux fenêtres.
- JOINT seul change des décisions : août–septembre 64 R/71 D, BA 54,425 contre LAST 54,954, b −1,945 pp. Novembre–décembre 74 R/67 D, BA 57,592 contre LAST 57,019, b −0,606 pp, COUNT8 b −0,646. Dans cette seconde fenêtre, classe 0 31 R/46 D et classe 1 43 R/21 D ; le gain ponctuel net dépend de la classe. Les témoins REV, ROT et LAG répliquent LAST ; JOINT ne les domine donc pas par la borne. Le code JOINT a un alphabet différent d'EXC : 1142/1155 différences numériques ne mesurent pas une distance de sens.
- 18/20 alias LAST, 0/20 b positives LAST ou COUNT8, 0/20 ≥60 %. Maximum libre et dual 58,213 % (EXC, JOINT ou JOINT-REV en novembre–décembre). La grammaire n'offre pas le plafond visé même avec choix rétrospectif des cellules.

**Décision :** arrêter ce transport sans réoptimiser les seuils. Ce résultat, le résidu mondial J1 et l'ablation J1 montrent que changer un motif de code n'est pas changer une prévision. Continuer les autres pistes.
