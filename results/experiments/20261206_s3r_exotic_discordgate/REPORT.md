# H1-141 · DISCORDGATE

**Aucun progrès établi au-dessus de CUT.** Sur 43 800 origines, atténuer la prévision CUT en cas de contradiction Bitstamp–Binance à l'heure précédente donne **55,731 % contre 55,714 %** (+0,017 point ; IC apparié mensuel 95 % [−0,041 ; +0,078]). Quatre années strictement positives contre CUT ne suffisent pas : la borne corrigée reste négative et le témoin inter-places retardé d'une heure est presque identique (+0,001 point face à ce témoin). Le Brier monte de 0,245642 à 0,245690.

| Variante | Déclenchements | Décisions modifiées vs CUT | Précision équilibrée |
|---|---:|---:|---:|
| CUT gelé | 0 | 0 | 55,714 % |
| Contradiction Binance–Bitstamp, dernière heure disponible à −1h | 2 936 | 223 | 55,731 % |
| Même contradiction à −2h | 2 935 | 239 | 55,730 % |
| Contradiction entre deux heures de Bitstamp | 20 647 | 1 712 | 55,484 % |
| Moyenne systématique sur les heures éligibles | 38 046 | 3 195 | 55,263 % |

Les deux derniers témoins s'activent beaucoup plus souvent. Les battre ne démontre ni l'utilité de la synchronicité inter-places ni un gain au-dessus de l'absence de correction. La règle sans apprentissage prend la moyenne fixe de deux prévisions gelées sur certains cas, et garde CUT ailleurs ; même cible, seuil, calendrier et cohorte. Sources H1 pré-2022, réserves intactes et nulle série publiée par cas. Tests de causalité, neutralité du prix plat, trou exact et replay octet à octet passés. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.discordgate --out exotic141`, NumPy 2.3.5.

[Protocole préalable](../../../research/s3r_exotic/PROTOCOL_141_DISCORDGATE.md) · [Code](../../../research/s3r_exotic/discordgate.py) · [Métriques et provenance](metrics.json).
