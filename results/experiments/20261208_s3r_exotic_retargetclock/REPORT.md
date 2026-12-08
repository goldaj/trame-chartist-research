# H1-543 RETARGETCLOCK

Vérifier si les ajustements de difficulté pourraient constituer une horloge d'événements distincte des halvings. Quatre requêtes historiques dans l'[API Esplora](https://github.com/Blockstream/esplora/blob/master/API.md), aucune donnée de marché. Les 10 hauteurs de chaque lot se suivent et leurs hachages se chaînent. Les cibles changent à la frontière et sont constantes de chaque côté dans le lot. La règle de calcul du réseau est documentée dans [Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/master/src/pow.cpp).

| Frontière | Variation de difficulté | En-tête moins temps médian | Six blocs supplémentaires, différence d'en-têtes |
|---:|---:|---:|---:|
| 628 992 | +0,916 % | 28 min 31 s | 34 min 50 s |
| 631 008 | −6,003 % | 58 min 25 s | 1 h 57 min 40 s |
| 681 408 | −12,608 % | 45 min 58 s | 25 min 52 s |
| 683 424 | +21,533 % | 43 min 54 s | 1 h 09 min 28 s |

Variation calculée par cible précédente / cible nouvelle, moins un. L'écart des deux horloges est large face à une heure et le nombre de confirmations n'est pas une durée fixe. Ni l'un ni l'autre n'atteste la première réception. Une étape utile consiste à rapprocher ces hauteurs d'un registre de premières observations qui est lui-même historiquement qualifié. Aucune future date effective de retarget n'entre dans une prévision, aucun score.

[Protocole avant appels](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/retargetclock_h1.py). Deux fixtures du format compact, quatre réponses, réserve 2022–26 fermée, aucun ordre.

Commande : `python research/token_grammar/retargetclock_h1.py exotic543/a` (quatre appels en lecture seule).
