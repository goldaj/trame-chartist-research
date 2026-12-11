# H+1 · Les trois votes figés réunis plafonnent exactement à 59,288 %

La [borne lâche](../20261211_valid_zec_selector_bound/REPORT.md) ne tranchait pas pour l’ensemble des deux votes ZEC et du vote BTC 6 h. On a donc rejoué les [trois bras gelés](../20261211_h1_btc_zec_conflict/PROTOCOL.md) et dédoublonné les réparations. Sur les **43 800 origines** de CUT :

| Choix disponibles à l’oracle en plus de CUT | Corrections distinctes | Précision équilibrée maximale |
|---|---:|---:|
| ZEC frais | 650 | 57,193 % |
| ZEC frais ou retardé | 1 166 | 58,372 % |
| Les deux votes ZEC ou BTC 6 h | 1 567 | **59,288 %** |

Le troisième bras ajoute 401 corrections distinctes, pas les 1 118 obtenues en le considérant seul. Même avec une sélection parfaite a posteriori et zéro erreur créée, il manque au minimum **304** nouvelles corrections hors de ces trois bras, en supposant qu'elles concernent la classe la plus rare. L'oracle lit la vérité terrain : c'est une borne sur les sorties existantes, **pas** un modèle. Pas de routeur à entraîner sur ces seules sorties pour viser 60 %. Les sources nouvelles peuvent toujours apporter des corrections différentes.

Deux rejeux identiques, même garde et mêmes empreintes que le test d'origine. Les prix et décisions individuelles ne sont pas publiés. [Code](oracle.py) · [Agrégats](metrics.json).
