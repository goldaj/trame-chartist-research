# VALID — Le 60,26 % exploratoire redescend sous 60 % en perdant un jour minoritaire

Rejeu strict du [pilote J+1 rebond/chute](../20261216_d1_intraday_recovery_pressure/REPORT.md). Cette fois on mesure l’incertitude du score **absolu**, pas seulement son écart à TWIN. Chaque réplication du bootstrap tire 12 mois avec remise en recalculant les effectifs par classe.

| Lot | Score équilibré | Borne inférieure unilatérale exploratoire 95 % | Score si on enlève successivement un mois | Semestres |
|---|---:|---:|---:|---:|
| 2020 | 60,260 % | **55,865 %** | 58,321–61,431 % | 60,174 / 59,325 % |
| 2021 | 51,417 % | **47,644 %** | 50,149–52,367 % | 51,746 / 51,212 % |

En 2020, cinq des douze retraits d’un mois ramènent le score sous 60 %. À effectifs fixes, **une seule** direction minoritaire devenue fausse suffit à le faire, ou deux dans la classe majoritaire. En 2021, aucun retrait de mois n’approche 60 %. Le point de 2020 reste un résultat gelé à expliquer, pas une base confirmée ni un candidat à retoucher sur la réserve.

[Protocole](PROTOCOL.md) · [Calcul](check.py) · [Agrégats](metrics.json). Rejeu `python check.py pressure.py parent.py base.py`. Lots exploratoires déjà vus, donc même une borne plus haute n’aurait pas remplacé une confirmation indépendante.
