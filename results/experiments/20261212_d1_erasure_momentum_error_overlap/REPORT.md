# J+1 : trois corrections du momentum sont propres à ce bras

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Les deux rejeux concordent exactement sur les 183 origines, cibles et probabilités de TWIN. Aucun sélecteur n’a été entraîné.

| Erreurs TWIN réparées | Non-hausses (88 jours) | Hausses (95 jours) |
|---|---:|---:|
| Multi-actifs seul | 5 | 3 |
| Momentum seul | 0 | 3 |
| Les deux | 1 | 1 |

Sur les 83 erreurs de TWIN, les deux bras couvrent ensemble 13 corrections distinctes. Les deux erreurs introduites par le momentum surviennent aussi dans le bras multi-actifs. Un choix **après coup** entre TWIN et le multi-actifs monterait au plus à **60,323 %** ; entre les trois bras, **61,902 %**. Si on retire octobre, même ce choix parfait retombe à **59,290 %** (maximum **63,816 %** sans juillet). Ce n’est pas un gain exploitable : il est impossible de choisir après coup en prévision, et les trois corrections complémentaires ne suffisent pas à justifier un nouveau réglage sur le même semestre.

Rejeu : placer les scripts des deux expériences précédentes dans le même dossier que `check.py` sous `july_input.py` et `mask_ablation.py` ; lancer avec quatre arguments : gel TWIN, gel multi-actifs, dossier ETH juillet, dossier ETH historique. Les sources et empreintes sont celles des protocoles parents ; agrégats Binance Vision CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun prix, prévision par cas, poids ni accès à la réserve.
