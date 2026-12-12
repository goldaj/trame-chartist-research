# H+1 : le corridor de pentes ne bat ni CUT ni ses témoins

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). **43 821 cibles TRAIN**, **43 800 origines MONITOR** avec support commun complet. **16 174** ruptures de corridor à l’origine. Le découpage est daté à la révélation, même si le segment se termine une heure avant. L’empreinte des données pré-2022 et celle du fichier CUT correspondent ; le préfixe et le reflet passent.

| Bras sur 43 800 origines | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 55,714 % | — |
| Mouvement et âge | 55,527 % | 462 / 542 |
| Mouvement, âge et lettre fraîche | 55,508 % | 590 / 678 |
| Mêmes champs, lettre à H−24 | 55,520 % | 464 / 547 |

La lettre fraîche perd **0,206 point** contre CUT (IC apparié par semaines **−0,367 à −0,056**) et **0,019 point** contre les mêmes frontières sans lettre (IC **−0,136 à +0,105**). L’écart contre la lettre retardée est aussi compatible avec zéro. La distinction formelle des mots n’a pas montré d’amélioration de direction ; pas de promotion ni de nouveau choix de tolérance sur cette cohorte.

Rejeu : avec le fichier CUT et les données épinglés dans les agrégats, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` depuis le cache. Aucun prix, prévision par cas, poids, opération ni accès à la réserve.

*Rattachement au registre : [contrôle SLOPEBAND](../20261212_gram_slopeband_family_audit/REPORT.md). Variante de la même famille, non comptée comme nouvelle grammaire canonique. Aucun résultat de ce backtest n’a été modifié.*
