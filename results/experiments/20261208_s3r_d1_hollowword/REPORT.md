# D1-435 HOLLOWWORD
Les petits corps ne créent pas de lettre, mais les silences gardent leur durée observée. Le seuil relatif est fixé par les huit heures antérieures. [Protocole](PROTOCOL.md) gelé avant calcul (`7d937e3`), garde deux heures, 1 826 origines / 1 706 ajustables. 3,92 lettres par mot en moyenne ; 188 origines (11,02 %) n'ont pas deux lettres et donc aucun intervalle. Tourner les délais sans changer leur distribution ou les lettres modifie 1 018 mots (59,67 %).

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Délais réels | 52,970 % | 0,248180 |
| Délais tournés | 53,114 % | 0,248176 |
| Délais uniformisés | 52,851 % | 0,248193 |
| Marges seules | 53,173 % | 0,248160 |
| TWIN | 54,521 % | 0,247736 |

157 décisions modifiées. Écart face à TWIN −1,551 point, IC mensuel 95 % [−2,783 ; −0,282]. Aucun avantage établi de l'ordre des délais par rapport aux témoins. 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/hollowword_d1.py) et [métriques](metrics.json). Fixtures : mêmes lettres avec silences différents, zéro ou une lettre, causalité. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.hollowword_d1 daily435/a
```
