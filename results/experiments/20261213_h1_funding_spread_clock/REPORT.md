# H+1 — Le vrai ordre du financement ETH–BTC fait moins bien que la permutation

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Bras, mêmes 8 760 heures de 2021 | BA | Brier | Réparées / dégradées vs CUT |
|---|---:|---:|---:|
| CUT | **53,807 %** | **0,248220** | — |
| Marge, âge, moyenne et dispersion du spread | 53,597 % | 0,248850 | 165 / 183 |
| + ordre réel du spread | 53,393 % | 0,248955 | 178 / 214 |
| + ordre permuté à histogramme identique | 53,642 % | 0,248875 | 172 / 186 |

Le vrai ordre fait **−0,204 point** contre le profil seul (IC descriptif apparié par blocs 672 h **[−0,373 ; −0,056]**), **−0,249** contre sa permutation (**[−0,407 ; −0,096]**), et **−0,415** contre CUT. Le témoin utilise les six mêmes règlements et le même âge. À [J+1](../20261213_d1_funding_spread_clock/REPORT.md), le vrai ordre dépasse légèrement la tête sans ordre et sa permutation sans écart concluant, tout en restant sous TWIN. La différence de signe relative au témoin ne se transfère pas d'un horizon à l'autre ; la tête H+1 connaît aussi l'âge. Ce n’est ni deux réplications indépendantes, ni un motif de retoucher la permutation ou le seuil.

8 717 heures TRAIN actives (1 091 derniers règlements distincts), 8 760 heures MONITOR actives (1 096 derniers règlements), pas de trou dans cette grille 2021. Paire exacte à la milliseconde et marge de deux heures après ce timbre, sans preuve de réception réelle. Deux exécutions identiques, empreintes vérifiées, pas de prix, de poids ou prévisions par cas publiés, réserve intacte. Rejouer : `OPENBLAS_NUM_THREADS=1 python run.py ARCHIVE_LOCALE_CUT DOSSIER_BTC_ZIP DOSSIER_ETH_ZIP`.
