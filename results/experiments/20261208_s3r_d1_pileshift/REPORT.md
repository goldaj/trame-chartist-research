# D1-364 · PILESHIFT : l’amplitude et le volume ne sont pas des types interchangeables

Sur les 1 706 jours ajustables, les deux manières de typer une lettre concordent dans 60,77 % des cas. La pile laisse 7,63 lettres ouvertes lorsque le type est l’amplitude, contre 5,78 pour le volume et 6,38 si on permute les types de volume. Même alphabet binaire et mêmes règles, mais des phrases différentes.

| Entraînement → évaluation | Direction équilibrée J+1 | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Amplitude → volume | 52,538 % | 0,247859 |
| Volume → volume | 53,156 % | 0,247732 |
| Amplitude → amplitude | 53,148 % | 0,247669 |
| Volume permuté → volume permuté | 52,927 % | 0,247727 |
| Marges simples | 52,715 % | 0,247726 |

À 1 826 décisions, le transfert répare 93 erreurs et dégrade 126 réponses. Il perd −1,983 point face à TWIN (IC apparié mensuel [−3,485 ; −0,534]), et −0,618 point face au volume appris sur la même surface (IC [−1,726 ; +0,424]). Ce test ne permet pas de rejeter l’idée de transfert pour tous les types, mais ces deux types ne justifient pas de prolonger l’ajustement sur le même lot.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/pileshift_d1.py), [agrégats](metrics.json). Deux répliques identiques ; collision des surfaces, séparation train/test et garde temporelle contrôlées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/pileshift_d1.py daily364/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
