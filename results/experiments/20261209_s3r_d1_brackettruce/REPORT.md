# D1-807 · BRACKETTRUCE

**Unanimité syntaxique fréquente, sans gain de direction établi.** Fusionner deux lettres par le signe de leur somme ne donne pas toujours le même résultat selon les parenthèses. Pour les trois lettres ++− on obtient 0 ou + ; après un quatrième +, les cinq arbres possibles donnent +. La grammaire émet à cette réconciliation, pas à l’unanimité immédiate. En temps réel, seules les lettres du préfixe terminé sont utilisées.

| Variante | Jours d’émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| Voix M1, tous les arbres | 1 728 | 53,250 % | 54,029 % |
| Voix M5, tous les arbres | 1 751 | 52,462 % | 53,182 % |
| Voix M1, seulement arbre gauche et arbre droit | 1 768 | 51,640 % | 53,792 % |
| Voix M1, sans exiger d’ambiguïté antérieure | 1 826 | 52,411 % | 52,987 % |
| TWIN gelé | repli, 1 826 jours | 54,521 % | 54,521 % |

À horloge égale, le vote de cinq petites bougies se distingue du corps de l’agrégat M5. Les deux émettent ensemble 1 661 jours : alors M1 long 53,588 %, M5 long 52,555 %, TWIN 53,888 %. Sur tout le lot, M1 long change 206 décisions, écart −0,491 point (IC mois 95 % [−1,922 ; +0,847]), Brier 0,247898 contre 0,247736. L’entraînement long fournit 1 151 fermetures contre 590 et gagne nominalement 0,779 point sur le court, sans faire mieux que TWIN. L’état d’ambiguïté et son retour à l’unanimité sont descriptifs, pas une preuve sur le prix futur.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/brackettruce_d1_807.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures de symétrie du signe, préfixe ambigu et suffixe sans modification. Réserve 2022–26 fermée, prédictions individuelles privées. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/brackettruce_d1_807.py /tmp/trame-brackettruce
```
