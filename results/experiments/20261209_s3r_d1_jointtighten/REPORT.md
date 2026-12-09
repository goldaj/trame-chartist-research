# D1-808 · JOINTTIGHTEN

**La structure apparaît, mais le TRAIN long diminue nettement la précision.** Deux alphabets binaires (corps et asymétrie des mèches) peuvent devenir chacun moins prévisibles au même instant que leurs combinaisons le deviennent davantage. Le token ferme au premier tel événement après observation des quatre paires. C’est une propriété exacte des comptes à l’instant de la coupure, pas une affirmation de dépendance stable.

| Variante | Jours d’émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, marginales en hausse, paire en baisse | 1 585 | 54,631 % | 51,801 % |
| M5, même règle | 953 | 53,249 % | 53,267 % |
| M1, baisse de l’entropie jointe seule | 1 818 | 54,207 % | 53,971 % |
| M1, hausse d’information mutuelle seule | 1 816 | 54,216 % | 53,335 % |
| TWIN gelé | repli, 1 826 jours | 54,521 % | 54,521 % |

Le nombre d’exemples TRAIN de la règle M1 double (260 → 526). Le résultat long, variante principale, perd 2,720 points face à TWIN (IC95 % par mois [−4,499 ; −0,987]), Brier 0,248260 contre 0,247736, 239 décisions modifiées. La variante courte est nominalement +0,111 point sur l’ensemble ; elle reste sous TWIN sur les 842 fermetures communes avec M5 (51,936 % contre 52,289 %). Aucune promotion de ce petit écart exploratoire. Les fermetures M1 strictes arrivent après 110 min en moyenne, contre environ 20 min pour les témoins simples ; leur chronologie et leurs cohortes diffèrent.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/jointtighten_d1_808.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures des variations d’entropie, du préfixe et de la non-réécriture. Données individuelles privées, réserve 2022–26 fermée. Commande depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/jointtighten_d1_808.py /tmp/trame-jointtighten
```
