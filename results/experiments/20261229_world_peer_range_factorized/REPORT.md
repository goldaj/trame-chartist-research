# Vraisemblance factorisée des votes géométriques monde

29 décembre 2026 01 h 37. [Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), commit préalable `1c22020fd367ddff848eb48e45c3e174f20f120f`. 16/16 SHA, 441 fixtures, fixture neutralité à 10⁻¹⁵, deux sorties identiques. Parité des cinq témoins : 40/40 BA, NLL et deltas appariés vs COUNT exactement égaux au pilote. 64 évaluations, dont 40 replays et 24 nouveaux bras évalués.

| Actif / fenêtre | LAST | COUNT | RANGE | MID | JOINT | FACT-RANGE | FACT-MID | FACT-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,968 % | 52,201 % | 54,149 % | 49,629 % | 50,308 % | 53,283 % | 52,983 % |
| BTC 2020–21 | 57,362 % | 59,011 % | 53,847 % | 57,153 % | 53,599 % | 54,981 % | 58,603 % | 55,009 % |
| ETH 2019 | 56,510 % | 53,396 % | 56,049 % | 53,140 % | 55,099 % | 55,510 % | 52,964 % | 47,595 % |
| ETH 2020–21 | 55,271 % | 55,506 % | 52,357 % | 53,999 % | 54,290 % | 52,095 % | 53,281 % | 52,217 % |
| XRP 2019 | 58,100 % | 56,267 % | 54,555 % | 59,495 % | 54,238 % | 53,326 % | 54,630 % | 51,365 % |
| XRP 2020–21 | 56,684 % | 57,538 % | 53,928 % | 56,166 % | 54,985 % | 56,298 % | 57,226 % | 53,945 % |
| LTC 2019 | 53,709 % | 54,332 % | 53,709 % | 55,465 % | 56,682 % | 57,477 % | 55,000 % | 47,710 % |
| LTC 2020–21 | 53,245 % | 51,533 % | 51,041 % | 52,095 % | 51,871 % | 51,747 % | 50,010 % | 53,088 % |

| Actif / fenêtre | FACT-RANGE : borne vs COUNT (pp) | FACT-MID : borne vs COUNT | FACT-LAG : borne vs COUNT |
|---|---:|---:|---:|
| BTC 2019 | -5,195 | -3,145 | -3,140 |
| BTC 2020–21 | -7,308 | -3,020 | -6,901 |
| ETH 2019 | -1,347 | -3,395 | -9,999 |
| ETH 2020–21 | -6,016 | -4,497 | -5,938 |
| XRP 2019 | -7,098 | -3,507 | -11,498 |
| XRP 2020–21 | -2,989 | -2,919 | -6,170 |
| LTC 2019 | -0,012 | -1,028 | -9,223 |
| LTC 2020–21 | -2,294 | -3,122 | -0,958 |

**Conclusion.** BTC 2020–21 FACT-MID 58,603 % contre JOINT 53,599 % (borne +1,702 pp) mais contre COUNT 59,011 % (71R/68H, BA −0,408 pp, borne −3,020). Les corrections brutes positives ne garantissent pas la précision équilibrée. FACT-RANGE 54,981 %, FACT-LAG 55,009 %. LTC 2019 FACT-RANGE 57,477 % contre COUNT 54,332 %, 29R18H, borne −0,012 pp ; 2020–21 51,747 % contre 51,533 %, et inférieur à LAST 53,245 %. Aucun bras factorisé ne bat robustement COUNT et LAST sur une fenêtre, encore moins sur deux. Factorisation réduit certains dommages du produit conjoint, ne fournit pas un nouveau signal exploitable. Ne pas augmenter le poids ni rechercher une coupure sur ces mêmes labels. Les quatre marchés partagent les dates ; aucune validation indépendante.

Aucun nouvel accès, aucune redistribution par origine, réserve 2022–26 fermée ; pas de décision de portefeuille.
