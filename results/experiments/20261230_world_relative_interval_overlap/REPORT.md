# Recouvrement inter-actifs d'intervalles normalisés — J+1

**Verdict : négatif, non promu.** Nouvelle caractéristique géométrique plutôt qu'un seuil de volume réajusté. Le recouvrement relatif ne change pourtant aucune décision BTC sur les fenêtres étudiées, même si les codes changent.

## Contrôle

[Protocole préalable](PROTOCOL.md), `7a347d2298f6048c32e5e967c369aae537d00f1c`, contient une coquille : trois familles nommées (RANGE, BODY, SEP), chacune avec rotation et retard, soit les neuf bras explicitement annoncés. Les neuf ont été calculés comme spécifié. Intervalles de rendement par rapport à la propre clôture précédente, arithmétique rationnelle, Jaccard intersection/union et séparation ordonnée ; pas de chemin intrabarre supposé. Normaliser individuellement empêche une unité de prix de dominer mécaniquement. Actifs BTC ETH XRP LTC en USD, 148 dates TRAIN. Les nouveaux bras sont appris nativement par actif, support ≥5 par classe, repli LAST ; aucun transfert de labels étrangers ni fit MONITOR. Les poids tournés ou retardés utilisent les signes du jour courant. Les classements portent sur des recouvrements d'intervalles, non sur la chronologie des transactions.

16 empreintes sources vérifiées, 796 fixtures rationnelles et d'échelle, 188 préfixes des nouvelles caractéristiques (+188 parents). 96/96 BA des 12 bras parent sur 8 fenêtres identiques. 72 nouveaux scores/témoins, 168 évaluations/rejeux. Deux exécutions identiques 13,417 s et 13,898 s ; SHA-256 JSON complet `184127ee790cd701d04753eacc56b81c7d35682d5e52d6659010970a30ff1a2e`. Métriques livrées en agrégats, parents réduits à BA. Bootstrap parent 1 000 blocs 30 jours, quantile 5 % apparié. Réserve 2022–2026 fermée.

## Résultat

- **BTC 2020–21 :** RANGE 57,362 %, 481/731 support, zéro différence LAST ; BODY 57,362 %, 540/731 support, zéro différence LAST malgré 122 codes différents de BODY-POS (comparaison de codes, pas équivalence sémantique). SEP 55,717 %, 606/731 support, 57 décisions modifiées (20R/37D), borne −3,276 points LAST, −2,749 COUNT-NATIVE. SEP, sa rotation et son retard produisent exactement les mêmes décisions (zéro R/D entre eux) sur les huit fenêtres.
- RANGE et ses deux témoins reproduisent LAST sur toutes les 24 comparaisons. BODY change 35/70 décisions ETH et 32/58 XRP, sans borne positive LAST. Pour BTC et LTC BODY ne change rien. Tous les témoins BODY ROT/LAG reproduisent LAST. Le maximum global 58,100 % (XRP 2019 RANGE) est LAST exact.
- 0/72 bornes positives LAST, 0/72 positives LAST+COUNT-NATIVE, 0/72 ≥60 %. On ne peut donc pas conclure que la normalisation économique fournit une préférence entre les directions. Le support absolu et la différence de tokens ne suffisent pas à changer une prévision. Il faudrait une représentation distincte et un test de capacité utile, sans modifier les seuils sur MONITOR.

| Actif | Période | Bras | Support | Changées | BA (%) | R/D LAST | b LAST | b COUNT | b rotation | b retard |
|---|---|---|---|---:|---:|---|---:|---:|---:|---:|
| BTC | 2019 | RANGE | 230/365 | 0 | 51,005 | 0/0 | 0,000 | -3,619 | 0,000 | 0,000 |
| BTC | 2019 | RANGE-ROT | 230/365 | 0 | 51,005 | 0/0 | 0,000 | -3,619 | 0,000 | 0,000 |
| BTC | 2019 | RANGE-LAG7 | 230/365 | 0 | 51,005 | 0/0 | 0,000 | -3,619 | 0,000 | 0,000 |
| BTC | 2019 | BODY | 255/365 | 0 | 51,005 | 0/0 | 0,000 | -3,619 | 0,000 | 0,000 |
| BTC | 2019 | BODY-ROT | 230/365 | 0 | 51,005 | 0/0 | 0,000 | -3,619 | 0,000 | 0,000 |
| BTC | 2019 | BODY-LAG7 | 230/365 | 0 | 51,005 | 0/0 | 0,000 | -3,619 | 0,000 | 0,000 |
| BTC | 2019 | SEP | 286/365 | 28 | 50,688 | 13/15 | -2,734 | -2,985 | 0,000 | 0,000 |
| BTC | 2019 | SEP-ROT | 286/365 | 28 | 50,688 | 13/15 | -2,734 | -2,985 | 0,000 | 0,000 |
| BTC | 2019 | SEP-LAG7 | 286/365 | 28 | 50,688 | 13/15 | -2,734 | -2,985 | 0,000 | 0,000 |
| BTC | 2020–2021 | RANGE | 481/731 | 0 | 57,362 | 0/0 | 0,000 | -2,303 | 0,000 | 0,000 |
| BTC | 2020–2021 | RANGE-ROT | 481/731 | 0 | 57,362 | 0/0 | 0,000 | -2,303 | 0,000 | 0,000 |
| BTC | 2020–2021 | RANGE-LAG7 | 481/731 | 0 | 57,362 | 0/0 | 0,000 | -2,303 | 0,000 | 0,000 |
| BTC | 2020–2021 | BODY | 540/731 | 0 | 57,362 | 0/0 | 0,000 | -2,303 | 0,000 | 0,000 |
| BTC | 2020–2021 | BODY-ROT | 481/731 | 0 | 57,362 | 0/0 | 0,000 | -2,303 | 0,000 | 0,000 |
| BTC | 2020–2021 | BODY-LAG7 | 481/731 | 0 | 57,362 | 0/0 | 0,000 | -2,303 | 0,000 | 0,000 |
| BTC | 2020–2021 | SEP | 606/731 | 57 | 55,717 | 20/37 | -3,276 | -2,749 | 0,000 | 0,000 |
| BTC | 2020–2021 | SEP-ROT | 606/731 | 57 | 55,717 | 20/37 | -3,276 | -2,749 | 0,000 | 0,000 |
| BTC | 2020–2021 | SEP-LAG7 | 606/731 | 57 | 55,717 | 20/37 | -3,276 | -2,749 | 0,000 | 0,000 |
| ETH | 2019 | RANGE | 230/365 | 0 | 56,510 | 0/0 | 0,000 | 0,528 | 0,000 | 0,000 |
| ETH | 2019 | RANGE-ROT | 230/365 | 0 | 56,510 | 0/0 | 0,000 | 0,528 | 0,000 | 0,000 |
| ETH | 2019 | RANGE-LAG7 | 230/365 | 0 | 56,510 | 0/0 | 0,000 | 0,528 | 0,000 | 0,000 |
| ETH | 2019 | BODY | 265/365 | 35 | 57,675 | 19/16 | -1,331 | 1,339 | -1,331 | -1,331 |
| ETH | 2019 | BODY-ROT | 230/365 | 0 | 56,510 | 0/0 | 0,000 | 0,528 | 0,000 | 0,000 |
| ETH | 2019 | BODY-LAG7 | 230/365 | 0 | 56,510 | 0/0 | 0,000 | 0,528 | 0,000 | 0,000 |
| ETH | 2019 | SEP | 309/365 | 40 | 55,571 | 19/21 | -3,134 | 0,674 | 0,000 | 0,000 |
| ETH | 2019 | SEP-ROT | 309/365 | 40 | 55,571 | 19/21 | -3,134 | 0,674 | 0,000 | 0,000 |
| ETH | 2019 | SEP-LAG7 | 309/365 | 40 | 55,571 | 19/21 | -3,134 | 0,674 | 0,000 | 0,000 |
| ETH | 2020–2021 | RANGE | 481/731 | 0 | 55,271 | 0/0 | 0,000 | -4,131 | 0,000 | 0,000 |
| ETH | 2020–2021 | RANGE-ROT | 481/731 | 0 | 55,271 | 0/0 | 0,000 | -4,131 | 0,000 | 0,000 |
| ETH | 2020–2021 | RANGE-LAG7 | 481/731 | 0 | 55,271 | 0/0 | 0,000 | -4,131 | 0,000 | 0,000 |
| ETH | 2020–2021 | BODY | 551/731 | 70 | 53,199 | 31/39 | -3,693 | -6,531 | -3,693 | -3,693 |
| ETH | 2020–2021 | BODY-ROT | 481/731 | 0 | 55,271 | 0/0 | 0,000 | -4,131 | 0,000 | 0,000 |
| ETH | 2020–2021 | BODY-LAG7 | 481/731 | 0 | 55,271 | 0/0 | 0,000 | -4,131 | 0,000 | 0,000 |
| ETH | 2020–2021 | SEP | 622/731 | 62 | 54,468 | 25/37 | -2,283 | -4,501 | 0,000 | 0,000 |
| ETH | 2020–2021 | SEP-ROT | 622/731 | 62 | 54,468 | 25/37 | -2,283 | -4,501 | 0,000 | 0,000 |
| ETH | 2020–2021 | SEP-LAG7 | 622/731 | 62 | 54,468 | 25/37 | -2,283 | -4,501 | 0,000 | 0,000 |
| XRP | 2019 | RANGE | 230/365 | 0 | 58,100 | 0/0 | 0,000 | -1,278 | 0,000 | 0,000 |
| XRP | 2019 | RANGE-ROT | 230/365 | 0 | 58,100 | 0/0 | 0,000 | -1,278 | 0,000 | 0,000 |
| XRP | 2019 | RANGE-LAG7 | 230/365 | 0 | 58,100 | 0/0 | 0,000 | -1,278 | 0,000 | 0,000 |
| XRP | 2019 | BODY | 262/365 | 32 | 57,496 | 16/16 | -3,073 | -1,523 | -3,073 | -3,073 |
| XRP | 2019 | BODY-ROT | 230/365 | 0 | 58,100 | 0/0 | 0,000 | -1,278 | 0,000 | 0,000 |
| XRP | 2019 | BODY-LAG7 | 230/365 | 0 | 58,100 | 0/0 | 0,000 | -1,278 | 0,000 | 0,000 |
| XRP | 2019 | SEP | 299/365 | 37 | 57,677 | 19/18 | -3,209 | -1,154 | 0,000 | 0,000 |
| XRP | 2019 | SEP-ROT | 299/365 | 37 | 57,677 | 19/18 | -3,209 | -1,154 | 0,000 | 0,000 |
| XRP | 2019 | SEP-LAG7 | 299/365 | 37 | 57,677 | 19/18 | -3,209 | -1,154 | 0,000 | 0,000 |
| XRP | 2020–2021 | RANGE | 481/731 | 0 | 56,684 | 0/0 | 0,000 | -1,261 | 0,000 | 0,000 |
| XRP | 2020–2021 | RANGE-ROT | 481/731 | 0 | 56,684 | 0/0 | 0,000 | -1,261 | 0,000 | 0,000 |
| XRP | 2020–2021 | RANGE-LAG7 | 481/731 | 0 | 56,684 | 0/0 | 0,000 | -1,261 | 0,000 | 0,000 |
| XRP | 2020–2021 | BODY | 539/731 | 58 | 55,209 | 22/36 | -2,727 | -2,353 | -2,727 | -2,727 |
| XRP | 2020–2021 | BODY-ROT | 481/731 | 0 | 56,684 | 0/0 | 0,000 | -1,261 | 0,000 | 0,000 |
| XRP | 2020–2021 | BODY-LAG7 | 481/731 | 0 | 56,684 | 0/0 | 0,000 | -1,261 | 0,000 | 0,000 |
| XRP | 2020–2021 | SEP | 599/731 | 62 | 54,965 | 23/39 | -2,977 | -2,572 | 0,000 | 0,000 |
| XRP | 2020–2021 | SEP-ROT | 599/731 | 62 | 54,965 | 23/39 | -2,977 | -2,572 | 0,000 | 0,000 |
| XRP | 2020–2021 | SEP-LAG7 | 599/731 | 62 | 54,965 | 23/39 | -2,977 | -2,572 | 0,000 | 0,000 |
| LTC | 2019 | RANGE | 230/365 | 0 | 53,709 | 0/0 | 0,000 | -3,429 | 0,000 | 0,000 |
| LTC | 2019 | RANGE-ROT | 230/365 | 0 | 53,709 | 0/0 | 0,000 | -3,429 | 0,000 | 0,000 |
| LTC | 2019 | RANGE-LAG7 | 230/365 | 0 | 53,709 | 0/0 | 0,000 | -3,429 | 0,000 | 0,000 |
| LTC | 2019 | BODY | 230/365 | 0 | 53,709 | 0/0 | 0,000 | -3,429 | 0,000 | 0,000 |
| LTC | 2019 | BODY-ROT | 230/365 | 0 | 53,709 | 0/0 | 0,000 | -3,429 | 0,000 | 0,000 |
| LTC | 2019 | BODY-LAG7 | 230/365 | 0 | 53,709 | 0/0 | 0,000 | -3,429 | 0,000 | 0,000 |
| LTC | 2019 | SEP | 263/365 | 33 | 54,955 | 19/14 | -1,109 | -1,186 | 0,000 | 0,000 |
| LTC | 2019 | SEP-ROT | 263/365 | 33 | 54,955 | 19/14 | -1,109 | -1,186 | 0,000 | 0,000 |
| LTC | 2019 | SEP-LAG7 | 263/365 | 33 | 54,955 | 19/14 | -1,109 | -1,186 | 0,000 | 0,000 |
| LTC | 2020–2021 | RANGE | 481/731 | 0 | 53,245 | 0/0 | 0,000 | -0,458 | 0,000 | 0,000 |
| LTC | 2020–2021 | RANGE-ROT | 481/731 | 0 | 53,245 | 0/0 | 0,000 | -0,458 | 0,000 | 0,000 |
| LTC | 2020–2021 | RANGE-LAG7 | 481/731 | 0 | 53,245 | 0/0 | 0,000 | -0,458 | 0,000 | 0,000 |
| LTC | 2020–2021 | BODY | 481/731 | 0 | 53,245 | 0/0 | 0,000 | -0,458 | 0,000 | 0,000 |
| LTC | 2020–2021 | BODY-ROT | 481/731 | 0 | 53,245 | 0/0 | 0,000 | -0,458 | 0,000 | 0,000 |
| LTC | 2020–2021 | BODY-LAG7 | 481/731 | 0 | 53,245 | 0/0 | 0,000 | -0,458 | 0,000 | 0,000 |
| LTC | 2020–2021 | SEP | 555/731 | 74 | 50,522 | 25/49 | -4,156 | -2,439 | 0,000 | 0,000 |
| LTC | 2020–2021 | SEP-ROT | 555/731 | 74 | 50,522 | 25/49 | -4,156 | -2,439 | 0,000 | 0,000 |
| LTC | 2020–2021 | SEP-LAG7 | 555/731 | 74 | 50,522 | 25/49 | -4,156 | -2,439 | 0,000 | 0,000 |

[Métriques agrégées](metrics.json) · [Code](run.py). Entrées historiques autorisées du parent, aucun prix, prédiction individuelle ou ordre publié.
