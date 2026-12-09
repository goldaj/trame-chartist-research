# D1-815 · GRAYMASK

**Les minutes sans échange n’expliquent pas à elles seules la rareté du token.** GRAYCHORD ferme quand quatre transitions orientées entre types de bougies sont suivies d’un saut diagonal. Les minutes qui ne donnent pas de lettre interrompent la phrase, même si du volume a été échangé. Diagnostic sans cible ni entraînement.

| Période naturelle | Dates M1 closes | Dates M5 closes | Minutes sans volume | Minutes échangées rejetées par la forme |
|---|---:|---:|---:|---:|
| TRAIN 2013–16 après purge (1 441 j) | 0,83 % | 3,19 % | 27,94 % | 55,32 % |
| MONITOR 2017–21 (1 826 j) | 39,21 % | 21,03 % | 2,88 % | 30,83 % |
| Hôtes 2021 seuls (365 j) | 69,32 % | 26,30 % | 0,40 % | 16,74 % |

On garde les prix et les lettres de 2021 puis on **ajoute** les interruptions historiques aux mêmes minutes de la fenêtre. Quatre appariements fixés à l’avance, tous avec donneurs plus anciens. Part des hôtes qui ferment après application du masque :

| Donneurs | Sans volume seul | Rejet de forme seul | Les deux |
|---|---:|---:|---:|
| 2013–14 | 32,26 % | 5,48 % | 0,48 % |
| 2015–16 | 26,85 % | 1,99 % | 0,82 % |
| 2017–20 | 61,23 % | 15,68 % | 15,34 % |

Les masques combinés anciens laissent **1–3** et **1–5** fermetures sur 365 selon le rejeu, alors qu'il y en a 253 sans masque. Le seul rejet de forme bloque plus fortement que le manque de volume dans ce test, mais il efface aussi plus de lettres (45–47 % du total contre 22–23 % pour le masque sans volume). Ajouter de rares interruptions peut paradoxalement créer un token en réinitialisant l’anneau : l’audit compte ces créations séparément des suppressions. Le masque moderne réduit lui aussi la couverture ; superposer deux séries d’interruptions n’est pas reproduire le marché ancien, ni isoler un effet causal de la liquidité.

Conséquence pour les prochaines coupes M1 : vérifier très tôt la couverture par époque, et distinguer la minute échangée de forme neutre d’une vraie absence d’échange. Tester une règle où une forme neutre devient une ponctuation typée, sans combler les minutes manquantes ni allonger rétroactivement les tokens. Aucun nouveau résultat de direction ou ajout au registre.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/graymask_d1_815.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; aucun prix ou résultat individuel publié, réserve 2022–26 fermée. Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/graymask_d1_815.py /tmp/trame-graymask
```
