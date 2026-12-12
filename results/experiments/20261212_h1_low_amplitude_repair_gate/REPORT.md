# H1 — La porte causale d’amplitude ne sélectionne pas les bonnes réparations

17 520 heures MONITOR 2020–21 ; 26 277 entraînement admissibles ; CUT **55,308 %**. Fréquence réelle d’amplitudes ≤0,5× médiane passée : **27,07 %**. Les deux seuils gelés TRAIN sont un score de 0,28519 et un écart de marque de 0,1131 pb.

| Bras | Couverture de la porte | Part de petites amplitudes | BA direction | Réparées / dégradées | Gain vs CUT, IC 95 % mensuel |
|---|---:|---:|---:|---:|---:|
| Censuré tout le temps | 17 520 | 27,07 % | 53,771 % | 1 793 / 2 063 | [−2,272 ; −0,797] pp |
| Score amplitude seul | 2 915 | 27,48 % | 55,068 % | 217 / 259 | [−0,577 ; +0,043] pp |
| Score + faible écart de marque | 1 466 | 28,85 % | 55,199 % | 113 / 132 | [−0,293 ; +0,060] pp |
| Même porte, décalée de 7 jours | 1 455 | 27,01 % | 55,058 % | 141 / 185 | [−0,478 ; −0,033] pp |

Couverture annoncée avant restriction aux désaccords. Le contraste d’amplitude trouvé **après** l’origine ne devient pas une règle directionnelle en lui substituant le diagnostic le plus immédiat. La porte fraîche enrichit de 1,78 point en petites amplitudes au total, insuffisant ici pour sélectionner les cas que CENSOR répare. Ne pas retoucher les seuils sur ce lot. Les prévisions candidates CUT/CENSOR sont inchangées ; la décision finale reste horodatée à l’origine et le code de la porte s’arrête à t−60s.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, mêmes imports que le [routeur H1](../20261212_h1_anchor_disagreement_router/REPORT.md) et `contribution.groups`. [Protocole](PROTOCOL.md). Aucun accès réservé.
