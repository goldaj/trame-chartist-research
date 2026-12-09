# D1-809 · GOLDSTRAIGHTEN

**La qualité du trajet change selon l’unité de compte, sans gain de direction établi.** Deux fenêtres glissantes de trois heures peuvent toutes deux monter ou toutes deux baisser dans les deux unités, alors que le chemin le plus droit passe d’USDT à PAXG ou l’inverse. L’efficacité est le rapport entre le déplacement net absolu et la somme des déplacements horaires absolus. BTC/PAXG est le quotient des deux paires Binance USDT, pas une paire directe ni de l’or physique.

| Variante | Précision sur les 1 826 jours, repli TWIN | Sur 198 jours ajustés par tous les bras |
|---|---:|---:|
| TWIN gelé | 54,521 % | 55,340 % |
| PAXG, coupe et champs | 54,173 % | 52,353 % |
| PAXG décalé de 7 jours | 53,732 % | 51,135 % |
| Même coupe PAXG, champs associés masqués | 54,351 % | 53,846 % |
| Trajectoire USD seule, coupe selon le changement d’efficacité | 53,664 % | 51,084 % |

473 jours ont les clôtures nécessaires, 342 ferment pour PAXG et 258 sont ajustables. La médiane de fermeture est 7 h. La variante principale change 40 décisions et perd 0,347 point sur le lot (IC95 % par mois [−1,002 ; +0,256]), Brier 0,248084 vs 0,247736. Sur ses 258 dates, 53,113 % contre 55,451 % pour TWIN. Les champs or ne battent pas non plus la même coupe avec seulement les champs USD. L’historique ne s’étend pas avant les données PAXG.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/goldstraighten_d1_809.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; correction de la fixture documentée avant tout calcul. Prédictions individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldstraighten_d1_809.py /tmp/trame-goldstraighten
```
