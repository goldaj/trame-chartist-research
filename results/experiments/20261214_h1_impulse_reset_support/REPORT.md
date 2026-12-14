# H+1 · Les files reprennent sur environ une heure sur 22 en historique exploratoire

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

Tertiles gelés sur 26 249 rendements horaires Bitstamp non nuls de 2017 à 2019, blocs de 60 minutes exactes, et une heure d’écart entre le dernier bloc utilisé et l’origine. Aucun résultat de direction n’a été lu.

| Année des origines CUT | Heures complètes | Deux blocs équilibrés | Premier bloc refusé | Reprise après remise à zéro | Coût moyen en gardant la mémoire | Reprise après tri local | Polarité non nulle après remise à zéro |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 8 760 | 1 620 | 748 | 386 | 75 | 491 | 275 |
| 2021 | 8 759 | 1 548 | 817 | 406 | 72 | 534 | 290 |

Les 24 mois contiennent des reprises dans les deux bras comparés. La première occasion de reprise testée est exactement quatre heures après le refus ; ce décompte ne compare donc pas des durées différentes. Le contrôle cumulatif n’émet jamais sans l’émetteur remis à zéro, comme dans la simulation. La remise à zéro ne valide pas toute la population : 792 reprises sur 17 519 heures, dont 565 non nulles ; les fenêtres se recouvrent, ce ne sont pas 792 expériences indépendantes.

Un test prédictif distinct devrait comparer le signal à un témoin de même nombre d’émissions, puis les bras au même front. Aucune valeur brute, prévision par cas, réserve ni ordre. Rejeu : `python check.py DOSSIER_MINUTES CUT54.npz`, empreintes vérifiées dans le code.
