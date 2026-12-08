# H1-522 CAUSALPHASE
Le pic relatif de volume d'un fragment passé donne le départ d'un rythme 3 contre 5 dans les quinze heures suivantes. [Protocole](PROTOCOL.md) gelé avant calcul (`d2d6e22`), 43 800 origines, 43 056 ajustables. Les deux rythmes conservent 5 et 3 emplacements et partagent une heure. Comparé au fragment de la veille, le réglage de phase change dans 86,69 % des fenêtres et le résumé effectivement dans 74,74 %.

| Origine de la phase | Exactitude équilibrée | Brier |
|---|---:|---:|
| Pic de volume du préfixe | 55,656 % | 0,245545 |
| Plus grand corps du préfixe | 55,663 % | 0,245535 |
| Pic de volume du préfixe de la veille | 55,650 % | 0,245545 |
| Phase fixe | 55,591 % | 0,245552 |
| Marges seules | 55,611 % | 0,245546 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,058 point, IC mensuel 95 % [−0,209 ; +0,091]. L'écart à la phase fixe (+0,066 point) recoupe zéro, de même que les autres contrastes. Rien n'établit que le volume soit la bonne horloge. Le mécanisme est différent du simple déphasage fixe, sans gain directionnel établi. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/causalphase_h1.py), [métriques](metrics.json). Fixtures : phase différente à suffixe identique, invariance du choix quand le suffixe change, support et garde. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.causalphase_h1 exotic522/a
```
