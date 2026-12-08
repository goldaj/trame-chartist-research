# D1-378 · VOLUMEESCAPE : le volume départage les lectures, sans gain de direction

Doubler le coût d’une lettre seule si son volume est au moins égal au repère de la fenêtre change le nombre de lectures optimales dans 36,05 % des 1 706 fenêtres ajustables. Les cas à plusieurs lectures optimales passent de 66,76 % à 55,86 %. La longueur du suffixe ouvert, elle, ne change que dans 4,87 % des fenêtres. Permuter le volume réduit aussi les égalités, à 53,87 %, sans modifier la règle de syntaxe.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Coût pondéré par le volume | 52,605 % | 0,247811 |
| Coût unitaire | 52,749 % | 0,247783 |
| Volume permuté | 52,893 % | 0,247731 |
| Marges simples | 52,707 % | 0,247774 |

Le bras pondéré reste derrière TWIN (−1,915 point, IC apparié mensuel [−3,665 ; −0,229]) et n’améliore aucun témoin. Une règle de coût peut lever des ambiguïtés sans apporter un signal sur le lendemain.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/volumeescape_d1.py), [agrégats](metrics.json). Deux répliques identiques ; coût unitaire strictement équivalent à MINESCAPE, exemple d’égalité départagée, invariance du préfixe et garde testées. La première fixture supposait à tort plusieurs lectures ; elle a été remplacée avant tout calcul BTC, sans changer l’algorithme ni le protocole. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/volumeescape_d1.py daily378/a`. Réserve fermée ; pas de sortie par origine.
