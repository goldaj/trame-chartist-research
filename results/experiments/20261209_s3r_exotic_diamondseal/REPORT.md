# H1-891 · DIAMONDSEAL

**On peut connaître la classe du mot plus tôt, pas mieux prédire le BTC.** Après normalisation par l’amplitude, une bougie satisfait |corps|+|déséquilibre des mèches|≤1. Si la somme des corps domine celle des mèches en valeur absolue de plus que le nombre de bougies restantes, elle ne peut plus perdre son rang, ni changer de signe ; le raisonnement vaut aussi quand les mèches dominent. L’horloge ferme dès ce certificat. La « boîte » traite les deux voies comme indépendantes et attend un écart deux fois plus large. Fixture et contrôle de toutes les heures : aucun désaccord de classe avec le fragment achevé.

| Lecture | Fermetures | Âge médian | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, certificat exact | 43 668 | 29 min | 55,601 % |
| M1, borne indépendante | 43 668 | 29 min | 55,606 % |
| M1, attente de la fin | 43 668 | 30 min | 55,604 % |
| M5, certificat exact | 43 721 | 30 min | 55,687 % |
| CUT gelé | repli, 43 800 origines | — | 55,714 % |

Les âges médians identiques de deux colonnes n’impliquent pas une égalité par paire : sur 28 500 cas M1, soit 65,3 % des fermetures, le certificat exact précède celui de la boîte ; avance médiane appariée de 1 min. Sur les 43 800 heures, la variante M1 change 348 décisions et perd 0,113 point contre CUT (IC 95 % par mois [−0,193 ; −0,034]) ; Brier 0,245665 contre 0,245642. Sur 43 602 heures où M1 et M5 ferment, M1 long 55,608 %, M5 long 55,692 %, CUT 55,720 %. Pour le M1 principal, entraîner sur 2015–16 donne 55,600 %, soit pratiquement le même score que le TRAIN long, malgré une couverture TRAIN de 16 199 contre 31 402 fermetures.

La garantie porte uniquement sur la classe dominante dans **une fenêtre déjà définie**, pas sur la prochaine classe ni le cours à H+1. Une résolution différente change la paire corps/mèches et la classe à certifier. [Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/diamondseal_h1_891.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; archive individuelle privée. Réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/diamondseal_h1_891.py /tmp/trame-diamondseal
```
