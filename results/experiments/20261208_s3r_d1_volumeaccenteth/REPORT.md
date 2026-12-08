# D1-423 VOLUMEACCENTETH — lire ETH/BTC aux heures actives de Bitstamp

Sur 1 826 jours comparables avec TWIN, **722** ont les deux historiques horaires alignés, **605** peuvent être ajustés. Les heures de la moitié supérieure des volumes Bitstamp servent d'accents au signe ETH/BTC et à son accord avec le corps BTC/USD. Les accents décalés ne changent pas le nombre d'heures retenues, mais changent la représentation dans **91,74 %** des fenêtres ajustables.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Alignement réel | 52,894 % | 0,247864 | 134 |
| Accents décalés de quatre heures | 53,021 % | 0,247827 | 122 |
| Accents fixes | 52,894 % | 0,247785 | 124 |
| Marges seules | 53,817 % | 0,247696 | 102 |

Écart face à TWIN −1,627 point, IC mensuel à 95 % [−2,778 ; −0,562]. Face au masque décalé −0,127 point [−0,845 ; +0,636]. Le masque change le token mais n'améliore pas la direction. Les probabilités de l'alignement réel et des accents fixes diffèrent malgré le même score de direction. Les cohortes ne constituent pas une validation indépendante entre places, et le prochain symbole n'est pas testé.

[Protocole](PROTOCOL.md), [statistiques et empreintes des archives](metrics.json), [code](../../../research/token_grammar/volumeaccenteth_d1.py). Tests : masque décalé avec masses conservées, barres bien closes, mutation future. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/volumeaccenteth_d1.py daily423/a
```
