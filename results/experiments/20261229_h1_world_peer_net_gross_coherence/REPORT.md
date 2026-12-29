# Transport H+1 de la cohérence nette/brute des pairs

Protocole préalable [1e5fe208](https://github.com/goldaj/trame-chartist-research/commit/1e5fe2081d4fe2ba0a84e262217ef49ccf4b3a32). 12 SHA, 1 429 TRAIN et 1 429 DEV, trois actifs, donc deux pairs plutôt que trois ; 36/36 BA historiques exactes, 24 nouveaux scores, 96 fixtures, 276 préfixes, deux replays identiques 12,702 /13,749 s, SHA-256 564664d765dfdf93060841e3d4f85a04b72566fa105535811fe1ab1ccb97bdab. Aucun accès réserve. Même seuil net/brut de 1/2 que J1, aucune recherche de paramètre.

| Cible | LAST | COUNT | NET5 | NET-SIGN | COUNT-NET5 | ROT5 | LAG5 | ABS-COHERENCE | MAG-RANK | NET-ONLY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56.902 | 55.510 | 53.548 | 56.902 | 53.014 | 55.816 | 55.082 | 56.902 | 54.804 | 52.855 |
| LTC | 53.355 | 53.355 | 52.779 | 53.355 | 52.779 | 52.779 | 54.700 | 52.973 | 51.948 | 51.805 |
| ETH | 55.160 | 54.392 | 55.160 | 55.160 | 54.392 | 55.283 | 54.753 | 55.160 | 54.392 | 52.913 |

BTC NET5 53,548% vs LAST 56,902 (52R/99D, borne −4,643 pp), vs COUNT −2,934, rotation −3,470 et retard −3,011. NET5/ROT5 383/1 429 états distincts et NET5/LAG5 885. NET-SIGN et ABS-COHERENCE reproduisent exactement LAST. Seulement deux N=0, répartition 620/89/2/101/617 ; les deux observations centrales ne sont pas un nouveau régime robuste. ETH NET5=LAST (55,160), témoin rotation55,283 ; LTC NET5=ROT5 et COUNT-NET5 (52,779) en BA et réparations/dommages, malgré 298 états distincts NET/ROT. LTC le retard LAG5 54,700 gagne 31R/10D, b+0,636 vs LAST/COUNT mais ce résultat local n'est pas le candidat testé et aucune borne positive vs lui-même. Zéro NET5 contre les quatre témoins. Le gain BTC J1 récent ne passe donc pas H1 et les périodes/actifs diffèrent, aucun 60% confirmé. Ne pas retenir une nouvelle longueur du retard à partir de ces résultats. [Borne complémentaire sur la combinaison J1](../20261229_world_peer_net_gross_coherence/ORACLE_BOUND.md).
