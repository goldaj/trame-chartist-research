# VALID : les horloges d’activité augmentent le plafond idéal, moins qu’un témoin aléatoire apparié

| Monitor commun | CUT | Oracle triangle | + horloges d’activité | + témoin temps fixe |
|---|---:|---:|---:|---:|
| 2020, 8 733 h | 56,811 % | 57,742 % | 58,853 % | 59,437 % |
| 2021, 8 692 h | 53,849 % | 54,619 % | 55,677 % | 56,299 % |

Le découpage fractionné/indivisible ajoute **97 / 92** corrections uniques à l’union triangle, en dessous même du 5e percentile des activations permutées (115 / 111) à fréquence égale par mois, classe CUT et marge. S’il était appliqué aveuglément comme union des bascules, il ajouterait aussi **158 / 156** dommages ; l’oracle suppose qu’ils sont tous évités. Le témoin à blocs fixes ajoute encore 51/54 bonnes corrections, même après les horloges. Pas de preuve de pouvoir de choix et les deux plafonds étendus restent sous 60 %. Arguments : les scripts des expériences `20261214_h1_kraken_native_triangle_heads` et `20261214_h1_kraken_activity_budget`, suivis des quatre artefacts épinglés. Réserve fermée.
