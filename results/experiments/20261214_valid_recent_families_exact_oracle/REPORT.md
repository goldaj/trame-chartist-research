# VALID : les dernières familles sont-elles complémentaires ?

Une décision peut changer à chaque origine. Plafond de l'oracle calculé après connaissance du signe BTC et limité aux trois familles récentes préspécifiées ; placebo à couverture commune, votes remélangés par mois et direction de référence. Ni trajectoires ni votes individuels publiés.

| Horizon | Support | Référence | Oracle sans aucune fausse bascule | Placebo (p05 / médiane / p95) | Minimum de bonnes bascules pour 60 % |
|---|---:|---:|---:|---:|---:|
| H1 | 8358/8759 | 53.813 % | 61.645 % | 62.958 / 63.295 / 63.637 | 541 |
| D1 | 348/364 | 55.838 % | 84.267 % | 84.169 / 85.647 / 87.568 | 15 |

Les bits 1/2/4 de `repair_signatures` désignent respectivement stablecoin, excursions ouvertes et dictionnaire ; le bitmask 0 compte les erreurs de référence qu'aucun ne répare sur le support retenu (dont les replis). Les six empreintes du code sont inscrites dans le rejeu, à fournir dans cet ordre : [peg H+1](../20261214_h1_joint_stablecoin_neutral_control/replay.py), [excursions H+1](../20261214_h1_interleaved_openstate/replay.py), [dictionnaire H+1](../20261214_h1_dictionary_agreement_reversal/replay.py), [peg J+1](../20261214_d1_three_asset_joint_stablecoin_token/replay.py), [excursions J+1](../20261214_d1_interleaved_openstate/replay.py), [dictionnaire J+1](../20261214_d1_centered_dictionary_path/replay.py). Les comptes agrégés sont dans [metrics.json](metrics.json). [Protocole](PROTOCOL.md) · [Code](replay.py). Aucun score observé pour l'oracle ni ouverture de la réserve.
