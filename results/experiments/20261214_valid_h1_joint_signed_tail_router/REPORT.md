# VALID · La tête conjointe aide un peu en 2021, pas en 2020

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

10 422 désaccords d’ajustement, puis 3 349 et 3 063 en suivi sur la grille complète de 8 760 heures par année. Le modèle conjoint apprend erreur et amplitude, mais il **n’utilise jamais l’amplitude réalisée** pour décider. Même unité d’information que le modèle binaire. Les probabilités de la tête « grande amplitude » sont évaluées sur le sous-ensemble qu’elle retient, avec repli CUT ailleurs.

| Routeur | BA 2020 | BA 2021 | Corrigées / ajoutées 2020 puis 2021 | Borne basse delta en 2020 puis 2021 |
|---|---:|---:|---:|---:|
| CUT | 56.830 % | 53.807 % | — | — |
| Binaire | 56.666 % | 53.751 % | 101/111 puis 153/155 | -0.436 puis -0.344 pt |
| Conjoint marginal | 56.612 % | 53.870 % | 91/106 puis 143/135 | -0.447 puis -0.267 pt |
| Conjoint sur grands mouvements anticipés | 56.708 % | 54.009 % | 57/66 puis 123/104 | -0.277 puis -0.023 pt |

Le conditionnement sur les grandes amplitudes prévues ajoute +0,202 point en 2021 (734 désaccords scorés, 227 décisions effectivement changées). Le témoin à nombre de bascules égal en fait autant ou mieux dans 4,49 % des tirages ; p empirique local, sans correction de multiplicité. La borne mensuelle reste négative et la même règle perd en 2020 (353 désaccords scorés). Les AUROC 0,494 et 0,526 de cette tête ne sont pas directement comparables aux AUROC calculées sur tous les désaccords.

L’oracle qui connaît chaque réponse plafonne à 74,037 % et 70,655 %. La construction du classement ne récupère donc pas cette marge. Conserver la règle au journal comme piste exploratoire, mais ne rien promouvoir ni modifier à partir de ces résultats. Mêmes trois entrées que le [test d’amplitude](../20261214_valid_h1_large_move_gate/REPORT.md). Aucun cours, cas unitaire, réserve ni ordre.
