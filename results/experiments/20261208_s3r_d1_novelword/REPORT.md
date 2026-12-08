# D1-420 NOVELWORD — les mots précédents choisissent la prochaine durée

Une paire de signes jamais vue dans la fenêtre fait passer le mot suivant de deux à quatre heures. La largeur est fixée avant de lire ce mot ; rien n'est recoupé après coup. Sur les **1 706 fenêtres ajustables** des 1 826 jours Bitstamp, la part moyenne de mots clos longs atteint 47,95 %, contre 35,20 % si l'on attend un mot de plus. 27,26 % restent avec un fragment ouvert, contre 60,79 % pour le témoin retardé. Les frontières diffèrent dans toutes les fenêtres, notamment parce que la toute première paire est nécessairement nouvelle. Le retard ne neutralise donc pas la distribution des durées.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Nouveauté immédiate | 53,215 % | 0,247799 | 192 |
| Largeur fixe | 53,020 % | 0,247912 | 234 |
| Nouveauté retardée | 52,148 % | 0,247951 | 206 |
| Marges seules | 52,707 % | 0,247774 | 188 |

L'écart face au retard atteint +1,068 point mais reste incertain, IC par mois à 95 % [−0,353 ; +2,521]. Face au découpage fixe : +0,195 point [−1,160 ; +1,625]. Aucun gain établi face aux témoins ou à TWIN. Si l'on souhaite isoler le rôle propre de la nouveauté, il faut un témoin qui apparie aussi les durées, plutôt que réutiliser seulement le retard. Le prochain symbole n'est pas testé.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/novelword_d1.py). Une mutation après la huitième heure préserve les frontières déjà émises ; deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/novelword_d1.py daily420/a
```
