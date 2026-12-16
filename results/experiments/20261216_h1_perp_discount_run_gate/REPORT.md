# H+1 — Une décote continue ne fait pas mieux qu’une décote fréquente

| Direction équilibrée BTC | 2021 S1, 4 344 h | 2021 S2, 4 416 h |
|---|---:|---:|
| CUT | 52,644 % | 54,950 % |
| Au moins 9 h en décote sur 12 | 52,847 % | 54,673 % |
| 9/12 et une série continue de 6 h | 52,869 % | 54,671 % |
| Suite de 6 h après rotation du même mot | 52,844 % | 54,648 % |

Le filtre de continuité ne change le score que de +0,022 et −0,002 point face au simple compte. L’heure de coupure du mot modifie 55/100 états du témoin circulaire. Face à CUT : +0,225 point en S1 [0,002 ; 0,485], puis −0,278 en S2 [−0,704 ; +0,091]. En S1 le compte simple et le témoin ont eux aussi un petit gain directionnel ; ni ordre spécifique ni robustesse confirmés. La continuité corrige 57/90 erreurs et en ajoute 48/103, Brier moins bon que les deux témoins sur chaque semestre.

Transfert du [test structurel](../20261216_gram_persistence_empty_gap_token/REPORT.md), archives et empreintes comme le [pilote du perpétuel J+1](../20261216_d1_perp_discount_transition_gate/REPORT.md). Rejeu `PYTHONPATH=. python check.py entrelacs.py chiral.py phase.py parent.py loader.py racine_trame`. Aucun fit ni réserve et pas de résultat 2020 sur cette archive.
