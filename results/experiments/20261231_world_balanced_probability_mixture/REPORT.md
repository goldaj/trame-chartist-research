# WORLD — mélange des probabilités équilibrées de quatre experts

**Non promu.** Le mélange égal et les poids causaux selon le Brier équilibré sur les 90 dernières réponses ne dépassent pas conjointement LAST et COUNT, ni en BA ni en perte. Les pondérations restent proches de 25 %. Aucun score ≥60 %. On ne retouche pas eta sur DEV.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json). Gel `b33c3c38969cb5a6a6cc5f47b2517e01d9af37d2`. Quatre actifs Bitstamp USD 2018–21, 148 exemples TRAIN, init332, DEV2019 et2020–21 ; réserve fermée. 96/96 parités des parents exactes, 24 scores de politiques nouveaux, pas de nouvel alphabet. Les probabilités utilisent un prior de classes égal ; Brier et log-loss **équilibrés par classe**, pas calibration population. Vraie réponse ajoutée seulement après la prévision. 

| Actif | DEV | Mélange | BA % | Borne vs LAST pp | Borne vs COUNT pp | Brier équilibré | Borne gain Brier LAST ×1000 | COUNT ×1000 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | MIX-0 | 49,974 | -2,041 | -2,841 | 0.252074 | -1,909 | -3,422 |
| BTC | 2019 | MIX-2 | 49,974 | -2,041 | -2,841 | 0.252078 | -1,920 | -3,431 |
| BTC | 2019 | MIX-8 | 49,974 | -2,041 | -2,841 | 0.252090 | -1,937 | -3,461 |
| BTC | 2020–21 | MIX-0 | 58,361 | 0,222 | -1,344 | 0.245380 | -0,962 | -2,817 |
| BTC | 2020–21 | MIX-2 | 58,361 | 0,222 | -1,344 | 0.245380 | -0,967 | -2,813 |
| BTC | 2020–21 | MIX-8 | 58,235 | 0,109 | -1,405 | 0.245377 | -0,965 | -2,811 |
| ETH | 2019 | MIX-0 | 56,343 | -1,166 | -0,050 | 0.246764 | -2,359 | -0,229 |
| ETH | 2019 | MIX-2 | 56,343 | -1,166 | -0,050 | 0.246765 | -2,358 | -0,231 |
| ETH | 2019 | MIX-8 | 56,343 | -1,166 | -0,050 | 0.246767 | -2,357 | -0,237 |
| ETH | 2020–21 | MIX-0 | 55,230 | -0,757 | -3,671 | 0.246850 | -0,531 | -3,490 |
| ETH | 2020–21 | MIX-2 | 55,230 | -0,757 | -3,671 | 0.246853 | -0,527 | -3,487 |
| ETH | 2020–21 | MIX-8 | 55,230 | -0,757 | -3,671 | 0.246864 | -0,539 | -3,478 |
| XRP | 2019 | MIX-0 | 58,100 | 0,000 | -2,400 | 0.244574 | -2,311 | -2,901 |
| XRP | 2019 | MIX-2 | 58,100 | 0,000 | -2,400 | 0.244583 | -2,315 | -2,913 |
| XRP | 2019 | MIX-8 | 58,100 | 0,000 | -2,400 | 0.244609 | -2,315 | -2,939 |
| XRP | 2020–21 | MIX-0 | 56,539 | -0,421 | -2,051 | 0.244788 | -0,249 | -2,007 |
| XRP | 2020–21 | MIX-2 | 56,539 | -0,421 | -2,051 | 0.244798 | -0,266 | -2,023 |
| XRP | 2020–21 | MIX-8 | 56,539 | -0,421 | -2,051 | 0.244827 | -0,313 | -2,039 |
| LTC | 2019 | MIX-0 | 53,131 | -1,929 | -1,663 | 0.250668 | -3,485 | -0,377 |
| LTC | 2019 | MIX-2 | 53,131 | -1,929 | -1,663 | 0.250668 | -3,479 | -0,383 |
| LTC | 2019 | MIX-8 | 53,131 | -1,929 | -1,663 | 0.250667 | -3,493 | -0,389 |
| LTC | 2020–21 | MIX-0 | 53,628 | -0,524 | -0,850 | 0.249467 | -1,405 | -1,602 |
| LTC | 2020–21 | MIX-2 | 53,628 | -0,524 | -0,850 | 0.249467 | -1,408 | -1,596 |
| LTC | 2020–21 | MIX-8 | 53,628 | -0,524 | -0,850 | 0.249469 | -1,425 | -1,579 |

## Lecture

- BTC 2020–21, mélange uniforme : **58,361 %**, contre LAST online57,362 %, COUNT online58,637 % et COUNT étendu59,011 %. 14 modifications par rapport à LAST (10 réparations classe0, 4 dégradations classe1), borne +0,222 pp, contre COUNT -1,344 pp (7R9D), COUNT étendu -1,355 pp (2R6D). Borne absolue55,235 %. Même décisions eta2 ; eta8 58,235 %, 10R5D. BTC 2019 49,974 % tous les mélanges, sans transfert du petit gain vs LAST.
- Brier récent mélange égal .245380 contre LAST .245653 (borne du gain -0,962×10⁻³) et COUNT .244949 (borne -2,817×10⁻³). La log-loss ne confirme pas non plus. Les trois poids moyens eta8 récents BTC oscillent entre environ 24,79 et 25,28 % sur les quatre experts : adaptation faible, pas une preuve que les changements de contexte sont détectables. Sur sept des huit fenêtres, les trois politiques ont exactement le même score BA ; cela ne prouve pas l'égalité de toutes les décisions. 
- 3/24 bornes BA positives contre LAST (toutes BTC récent, politiques dépendantes), 0 contre COUNT. 0/24 bornes Brier positives vs LAST ou COUNT ; 0 log-loss contre LAST, 3 contre COUNT (LTC2019 uniquement). Aucune supériorité robuste des pertes contre les deux témoins. XRP 2019 58,100 % alias LAST, ne pas confondre cible BTC et XRP.
- 16 SHA,175 géométries,6561 mots,188 préfixes, contrôles init/label et 60 troncatures/mutations de mélange. Deux reprises identiques4,645/4,501 s ; SHA-256 `f58aca14ae961e1834346f9c7645c8779194a196b69654f92934073d208543b2`. La comparaison ne teste pas toutes les méthodes d'agrégation possibles ; pas de décision financière ni réserve.
