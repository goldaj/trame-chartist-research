# Monde : l'emploi JOLTS paraît monter ou baisser selon le millésime comparé
Trois publications originales ; tables 1 et 2, totaux désaisonnalisés, niveaux en milliers. Distinct du [corpus sur démissions et licenciements](../20261209_s3r_d1_joltsseam/REPORT.md).

| Mois observé | Heure nominale de publication en UTC | Embauches / postes vacants, premier tirage |
|---|---|---:|
| Août | [12 octobre 14 h](https://www.bls.gov/news.release/archives/jolts_10122021.htm) | 60,56 % |
| Septembre | [12 novembre 15 h](https://www.bls.gov/news.release/archives/jolts_11122021.htm) | 61,88 % |
| Octobre | [8 décembre 15 h](https://www.bls.gov/news.release/archives/jolts_12082021.htm) | 58,59 % |

Entre les premiers tirages, les embauches augmentent dans les deux transitions. Dans les deux éditions suivantes, en prenant comme point de comparaison le mois précédent **tel que révisé dans cette édition**, elles reculent dans les deux transitions. Le rapport, lui, monte puis baisse dans les deux conventions : +1,32 / −3,29 points en premiers tirages, +0,75 / −3,16 en comparaison interne. Les révisions sont elles-mêmes de l'information publiée à l'annonce, pas une permission de réécrire un token au mois précédent. Garder trois objets séparés : flux, stock, rapport, et traiter l'effet de révision à part. Le rapport rapportant un flux mensuel à un stock en fin de mois n'est pas un taux de conversion des mêmes emplois.

Les trois PDF passent les contrôles d'empreinte, intitulé, colonnes et heure imprimée. Premier lancement interrompu par l'abréviation `Sept.` ; adaptateur limité au libellé et aucun chiffre imputé. Reproduction `python check.py DOSSIER_PDF` avec `pdftotext`. Trois éditions = deux transitions, aucune prévision, réserve fermée.
