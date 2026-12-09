# H1-905 · TEMPOCROWN

Les retournements du corps et des mèches font avancer deux horloges. À la première prise d’avance sur le dernier intervalle entre deux tics, on ferme uniquement si **le nouveau meneur vient de tiquer seul**. La voie qui ralentit et laisse l’autre prendre la tête ne suffit pas. Le témoin temporel accepte tout échange de meneur, le second compare les comptes plutôt que les intervalles. La fixture montre que les comptes peuvent rester dans le même ordre lorsque les rythmes locaux s’inversent.

| Découpage | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, tic exclusif du nouveau meneur | 18 853 (43,04 %) | 55,714 % | 55,740 % |
| M5, même règle | 244 (0,56 %) | aucun fit | 55,694 % |
| M1, tous les changements de meneur | 33 515 (76,52 %) | 55,397 % | 55,695 % |
| M1, meneur par nombre de tics | 14 345 (32,75 %) | 55,698 % | 55,694 % |
| CUT, référence gelée | — | 55,714 % | 55,714 % |

La minute courte ne change pas le score arrondi. Le TRAIN long ajoute 1 252 fermetures (944 → 2 196). L’écart principal sur 43 800 origines vaut **+0,026 point** (IC95 % par mois **[−0,042 ; +0,103]**), donc pas de gain établi. Brier 0,245619 contre 0,245642 ; résultat exploratoire. La coupure médiane de la variante principale arrive à 19 minutes contre 14 si tous les changements de meneur sont admis. La M5 courte n’a que 24 fermetures TRAIN quand 40 sont requises, et garde exactement CUT.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/tempocrown_h1_905.py) · [Métriques et empreintes](metrics.json). Deux répliques concordantes. Données individuelles privées, réserve 2022–26 fermée. Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tempocrown_h1_905.py /tmp/trame-tempocrown
```
