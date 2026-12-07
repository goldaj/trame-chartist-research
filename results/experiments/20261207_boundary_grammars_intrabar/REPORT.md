# TRAME · Rechercher les cassures à l’intérieur de la bougie

**À H+1, combiner les couloirs de cinq minutes et d’une heure donne 55,07 % de précision équilibrée**, contre 54,70 % avec les heures seules et 55,71 % pour CUT. Avec des coupures périodiques sur les cinq minutes, la combinaison atteint 55,10 %. Cet essai ne met donc pas en évidence de bénéfice propre à la synchronisation des cassures fines. À J+1, les heures seules atteignent 53,11 % et la combinaison avec les jours descend à 50,36 %.

## Ce que le second essai mesure

Le premier essai a trouvé un avantage de 0,83 point à H+1 lorsque les couloirs géométriques se ferment sur une cassure observée, face à la même suite de frontières retardée de 31 heures. Ce résultat a motivé une expérience à deux échelles. À H+1, le modèle lit le couloir de l’heure et celui de la dernière tranche de cinq minutes déjà close. À J+1, il lit le couloir du jour et celui de la dernière heure. Chaque lecture fine conserve l’histoire de ses sous-bougies précédentes. [Premier rapport](../20261207_boundary_grammars/REPORT.md)

Sept variantes partagent les mêmes cibles. Les couloirs peuvent agir seuls à chaque échelle ou être réunis dans un modèle à 48 arbres symétriques. Deux témoins gardent la géométrie de la grande bougie et changent les coupures de la petite. Le premier impose deux cadences de 6 et de 18 sous-bougies. Le second retarde les frontières de 31 sous-bougies, soit 2 h 35 à H+1 et 31 heures à J+1. La dernière variante mélange à poids égaux le modèle à deux échelles et la référence historique.

## Résultats

La **précision équilibrée (BA)** donne autant de poids aux hausses qu’aux non-hausses. La **justesse brute** indique la proportion de directions correctes. Une hausse est décidée lorsque sa probabilité dépasse la fréquence de hausse du jeu d’entraînement de l’année concernée. Une égalité entre deux clôtures compte comme non-hausse.

| Modèle | H+1 · BA | H+1 · justesse brute | J+1 · BA | J+1 · justesse brute |
|---|---:|---:|---:|---:|
| Grandes bougies seules | 54,70 % | 54,66 % | 50,00 % | 49,84 % |
| Sous-bougies seules | 54,58 % | 54,52 % | 53,11 % | 52,79 % |
| Deux échelles, cassures observées | 55,07 % | 55,06 % | 50,36 % | 50,27 % |
| Deux échelles, coupures fines périodiques | 55,10 % | 55,01 % | 50,10 % | 49,89 % |
| Deux échelles, coupures fines retardées | 54,97 % | 54,95 % | 51,19 % | 51,04 % |
| Référence historique CUT / additive FIRSTPASS | 55,71 % | 55,72 % | 54,52 % | 54,22 % |
| Moitié deux échelles, moitié référence | 55,48 % | 55,47 % | 53,61 % | 53,40 % |

La couverture fine est de **43 800 heures sur 43 800 et de 1 826 jours sur 1 826**. Pour être utilisable, la dernière sous-bougie doit se terminer à la clôture native, présenter un écart de clôture d’au plus un point de base en logarithme et avoir au moins 64 sous-bougies consécutives derrière elle, dernière incluse. Une lacune réinitialise les couloirs. Le modèle prévoit un repli vers la probabilité native si ces conditions échouent ou si l’entraînement fin est vide. Aucun repli n’a été nécessaire pendant les cinq années de test, pour les deux horizons.

## Apport de la petite bougie

Les écarts donnent la BA du modèle réunissant les deux couloirs à leurs coupures réelles, moins celle du modèle cité. Ils sont exprimés en points de pourcentage. Les intervalles à 95 % sont bilatéraux. La borne unilatérale corrigée tient compte des dix comparaisons annoncées sur les deux horizons.

| Comparaison du modèle à deux échelles | H+1 · écart [IC 95 %] | Borne corrigée H+1 | J+1 · écart [IC 95 %] | Borne corrigée J+1 |
|---|---:|---:|---:|---:|
| Grandes bougies seules | +0,36 [−0,02 à +0,75] | −0,15 | +0,36 [−1,93 à +2,65] | −2,71 |
| Sous-bougies seules | +0,48 [+0,05 à +0,90] | −0,08 | −2,75 [−5,23 à −0,30] | −5,99 |
| Deux échelles, coupures fines périodiques | −0,04 [−0,44 à +0,37] | −0,57 | +0,26 [−2,43 à +3,00] | −3,32 |
| Deux échelles, coupures fines retardées | +0,09 [−0,30 à +0,49] | −0,43 | −0,83 [−3,35 à +1,74] | −4,14 |
| Référence historique CUT / additive FIRSTPASS | −0,65 [−1,14 à −0,16] | −1,29 | −4,16 [−6,83 à −1,38] | −7,70 |

À H+1, les deux échelles corrigent 4 121 erreurs du modèle horaire seul et introduisent 3 944 erreurs, soit **177 directions correctes de plus**. Le gain de BA de 0,36 point s’observe quatre années sur cinq, avec une borne corrigée de −0,15 point. Face à CUT, le modèle à deux échelles ne devance la référence que deux années et perd 286 prévisions correctes sur la période. À J+1, il se classe derrière les sous-bougies horaires seules et derrière la référence chacune des cinq années. Les dix bornes corrigées sont négatives.

## Validation et reproduction

Les cinq années de test, de 2017 à 2021, sont les mêmes que dans le premier essai. Le protocole du second a été fixé après le constat sur les couloirs horaires et avant le calcul de ses propres prévisions. Il s’agit donc d’un suivi exploratoire sur une période réutilisée. L’entraînement de chaque pli précède l’année test avec un embargo de 20 heures ou de 20 jours. Chaque intervalle provient de 20 000 tirages mensuels appariés. L’évaluation exige cinq bornes corrigées positives et une avance sur la référence pendant au moins quatre années sur cinq. [Protocole](../../../research/boundary_grammars/PROTOCOL_INTRABAR.md)

Le protocole a été enregistré au commit `4168d532` et le calcul a utilisé la source `434f71fba9c548f64c16c376fda6adc658fe2aae`. Les deux exécutions produisent des JSON et des NPZ identiques octet pour octet. Un recalcul avec scikit-learn retrouve les deux taux pour chacun des sept modèles, sur toute la période et pour chacune des cinq années. Un calcul indépendant retrouve les dix intervalles appariés et leurs bornes corrigées. Les prévisions natives, les références et les cibles reproduisent à l’identique celles du premier essai.

Depuis la racine d’un checkout propre, reprendre les variables d’environnement et les archives `exotic54`, `daily38` et `run_a` produites par les commandes du premier rapport. Les fichiers NPZ de chaque prévision restent locaux. [Programme](../../../research/boundary_grammars/intrabar.py) · [Métriques H+1](metrics_h1.json) · [Métriques J+1](metrics_d1.json)

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.boundary_grammars.intrabar --data "$BTC_DATA" --archives "$BTC_WORK" --first-run "$BTC_WORK/run_a" --out "$BTC_WORK/cross_a"
python -m research.boundary_grammars.intrabar --data "$BTC_DATA" --archives "$BTC_WORK" --first-run "$BTC_WORK/run_a" --out "$BTC_WORK/cross_b"
diff -qr "$BTC_WORK/cross_a" "$BTC_WORK/cross_b"
```
