# D1-433 UNIONDEPTH
Mesurer le recouvrement des niveaux traversés par deux moitiés de huit bougies horaires. [Protocole](PROTOCOL.md) gelé avant calcul (`53053ad`), garde deux heures, 1 826 origines / 1 706 ajustables. Les deux ensembles couvrent conjointement 44,25 % de leur union, et au moins deux fois chacun sur 26,08 %. Mais **1 seule fenêtre sur 1 706** change le ratio d'intersection si on remplace chaque ensemble par son simple intervalle min–max (tolérance 10⁻¹²). Sur cet horizon, les trous du parcours n'apportent presque rien à ce champ. Le témoin pair/impair mélange les deux moitiés, augmente le recouvrement à 73,56 %, et ne contrôle pas les marges propres à chaque moitié.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Unions et profondeur | 54,029 % | 0,247842 |
| Enveloppes min–max | 54,122 % | 0,247818 |
| Groupes pair et impair | 53,588 % | 0,247763 |
| Marges seules | 53,961 % | 0,247757 |
| TWIN | 54,521 % | 0,247736 |

144 décisions modifiées. Écart face à TWIN −0,492 point, IC mensuel 95 % [−1,791 ; +0,903]. Aucun gain établi sur les témoins. Des plages horaires ne mesurent pas de transactions par niveau. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/uniondepth_d1.py) et [métriques](metrics.json). Fixtures : trous à enveloppe conservée, translation et causalité. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.uniondepth_d1 daily433/a
```
