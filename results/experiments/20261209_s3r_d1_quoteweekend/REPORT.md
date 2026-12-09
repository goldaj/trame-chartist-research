# D1-712 QUOTEWEEKEND · La différence entre cotations est plus petite à la journée le week-end

**Pas de gain directionnel : 53,943 %**, contre **54,521 %** pour TWIN, **53,986 %** sans distinguer le calendrier, et **54,240 %** pour une simple coupe en deux du même historique. La variante week-end change 39 directions par rapport aux marges. Écart −0,043 point, IC95 % par mois −0,717 à +0,658.

| Lecture du même historique BTC/USD et BTC/EUR | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Week-end UTC séparé | 53,943 % | 0,247830 | 71 / 87 |
| Mardi/mercredi séparés | 53,884 % | 0,247828 | 69 / 86 |
| Deux blocs de sept jours | 54,240 % | 0,247819 | 74 / 84 |
| Marges sans calendrier | 53,986 % | 0,247804 | 63 / 76 |

Sur les fenêtres de 14 jours, la médiane de l'écart de rendement des deux cotations, en valeur absolue rapportée à la taille usuelle des retours de la fenêtre, est de **6,89 %** le week-end contre **13,50 %** en semaine : environ la moitié. Le week-end est plus élevé dans **17,03 %** des fenêtres (recouvrantes, pas des observations indépendantes). Ce n'est pas le même objet que [l'audit horaire d'une seule semaine](../20261209_s3r_exotic_eurhour/REPORT.md), où le rapport de clôtures implicite bougeait davantage le week-end. On ne déduit ni un effet horaire stable ni un taux de change officiel de ce contraste.

Six archives annuelles EUR natives vérifiées, USD local avec référence empreinte, mêmes 1 826 jours et 1 706 corrections admissibles. Fin des entrées une journée avant l'origine, classification d'après le jour que la clôture termine, contrôles trou/unité/préfixe. Pondération inchangée des scores, pas de test indépendant ni réserve 2022–26. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/quoteweekend_d1_712.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/quoteweekend_d1_712.py daily712/a`.
