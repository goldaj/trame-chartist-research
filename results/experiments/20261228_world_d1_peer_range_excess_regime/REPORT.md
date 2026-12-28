# J+1 · régimes relatifs d'amplitude des pairs

**Pas de gain transférable.** Les plages inhabituelles des pairs distinguent des situations différentes du simple rendement absolu, sans améliorer la direction BTC du lot 2020–21. [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/c32964dd6ca6da029d342a8a20f687494d28566f/results/experiments/20261228_world_d1_peer_range_excess_regime/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA, 15 fixtures exactes d'invariance affine, 96 évaluations, 2 replays identiques SHA256 ba9275bec7b5ccc166f8c533c38ab260af1a61207b7d9fa6847b498ac971256c. 4 actifs, 2 fenêtres, aucun nouveau téléchargement ni réserve.

| Bras BTC | 2019 | 2020–21 | Δ réponses nettes vs COUNT 2020–21 | Borne vs COUNT pp |
|---|---:|---:|---:|---:|
| LAST | 51,005 | 57,362 | -10 | -2,698 |
| COUNT | 51,968 | 59,011 | 0 | 0,000 |
| PEER-RANGE | 53,581 | 52,101 | -47 | -10,402 |
| PEER-ABS | 50,290 | 52,928 | -41 | -9,845 |
| PEER-EXCESS | 53,483 | 51,362 | -48 | -11,129 |
| LAG-RANGE | 50,191 | 52,659 | -49 | -10,791 |
| LAG-EXCESS | 53,630 | 54,509 | -37 | -7,160 |
| OWN-RANGE | 54,312 | 56,452 | -27 | -5,023 |
| OWN-ABS | 52,270 | 52,281 | -44 | -9,678 |
| JOINT-RANGE | 54,678 | 52,119 | -49 | -10,629 |
| JOINT-EXCESS | 52,703 | 53,139 | -36 | -9,334 |
| JOINT-LAG-EXCESS | 50,293 | 53,495 | -40 | -8,477 |

Sur 731 jours BTC, 343 différences entre PEER-RANGE et PEER-ABS, 542 entre EXCESS et ABS, 474 entre range frais et retardé, 484 entre excès frais et retardé. Ce n'est pas une simple duplication du token COUNT. Mais PEER-EXCESS perd 48 réponses nettes ; JOINT-EXCESS perd 36. Le meilleur bras hors COUNT/LAST sur le dernier lot (OWN-RANGE) demeure en dessous, avec −27 réponses nettes. L'excès R−A peut être négatif à cause d'un écart d'ouverture ; ce n'est pas une estimation du trajet intrajournalier.

ETH 2019 : PEER-RANGE 58,490 % contre COUNT 53,396 %, +18 réponses et borne +1,109 pp, mais borne -2,114 pp vs LAST ; même règle 51,194 % en 2020–21 et -40 réponses vs COUNT. LTC 2020–21 : retard range 54,102 % (+19, borne +0,779 pp) surpasse la version fraîche mais pas LAST avec borne positive. Rien ne transporte robustement. Ne pas retoucher les 30 jours ni rechercher un seuil favorable après résultat. Aucun ordre, PnL ou promotion.
