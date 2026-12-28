# J+1 — horloge d'aire relative à la corde : pas de transfert

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/86d5e341ed158995de37777da1c359fa7351c25c/results/experiments/20261228_d1_chord_area_discordance_clock/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

60 évaluations, 15 625 mots synthétiques, 468 750 contrôles de préfixe/réflexion/échelle par mode-barre plus 93 750 contrôles de renversement. 15 564 mots ont des frontières DYN/REVERSE différentes. 803 durées de frontières exactement reprises au pas suivant. C=2∑P_j−(n+1)N : le renversement de l'ordre des déplacements conserve N et inverse C ; le calcul est causal sur préfixe achevé.

| DEV | LAST | AGE | LENGTH | EMIT | DYN | REVERSE | UNIT | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 49,578 % | 46,398 % | 51,040 % | 48,362 % | 50,921 % | 48,298 % | 50,559 % | 50,688 % | 49,391 % |
| 2016 | 53,068 % | 45,137 % | 53,059 % | 48,159 % | 49,112 % | 52,985 % | 49,551 % | 49,396 % | 51,053 % | 47,454 % |
| 2017 | 46,597 % | 50,408 % | 50,774 % | 48,658 % | 50,191 % | 49,840 % | 47,813 % | 49,335 % | 49,166 % | 51,096 % |
| 2018 | 44,368 % | 45,296 % | 51,068 % | 54,888 % | 52,834 % | 43,894 % | 48,585 % | 52,015 % | 50,841 % | 53,019 % |
| 2019 | 51,005 % | 45,821 % | 56,475 % | 48,879 % | 55,441 % | 50,090 % | 50,903 % | 54,614 % | 50,189 % | 51,817 % |
| 2020–21 | 57,362 % | 54,821 % | 52,768 % | 50,274 % | 51,485 % | 52,138 % | 53,899 % | 51,466 % | 47,615 % | 52,591 % |

2020–21 : DYN 157 fermetures dont 132 déclenchées, REVERSE 159/141, UNIT 128/84, FIX4 182. DYN/REVERSE diffèrent 726/731 tokens, UNIT 632, CLOCK-LAG 456. DYN 51,485 % contre LAST 57,362 %, 276 décisions modifiées, -54 bonnes réponses nettes, borne -9,570 %. Borne +0,494 point contre CLOCK-LAG, mais négative contre REVERSE/UNIT/FIX ; FIX4 a un score BA très proche malgré des décisions différentes et seulement −28 bonnes réponses nettes face à LAST.

2018 : DYN 52,834 % contre LAST 44,368 %, +32 bonnes réponses nettes, borne +3,337 points ; cette orientation de LAST est fragile avec l'amorce19, et les contrôles UNIT/FIX/LAG ne sont pas dépassés avec borne positive. En 2019 DYN 55,441 % et LENGTH 56,475 % vs LAST 51,005 % ; LENGTH +21 nettes, borne +1,387, mais 2020/21 52,768 %. Ici l'ordre change effectivement la représentation mais ne produit pas de signal transférable.

Aucun nouvel ajustement de seuil. CSV BTC/USD Bitstamp 2012–2021 seulement ; `node run.js <CSV limité aux 3654 lignes>`. Aucun prix, signal individuel ni poids publié, aucun accès réserve.
