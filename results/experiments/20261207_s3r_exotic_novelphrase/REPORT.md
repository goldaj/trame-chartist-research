# H1-431 · NOVELPHRASE : fermer quand une expression nouvelle apparaît

Le parseur LZ78 relit 24 lettres depuis un ancrage et n’émet que les nouvelles phrases. Par exemple, deux suites qui contiennent les mêmes lettres peuvent créer des entrées différentes selon l’ordre. À ancre fixe, ajouter une lettre ne réécrit aucune phrase déjà fermée ; le fragment ouvert est conservé comme préfixe. L’index du préfixe, la lettre et le suffixe ouvert permettent de restituer la suite. À chaque origine l’ancre roulante se décale : le résultat n’est pas un journal global dont l’ancien découpage resterait invariant lorsque la fenêtre change.

| Bras (43 800 origines) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Inventaire | 55,687 % | 0,245639 |
| Coupe fixe | 55,628 % | 0,245620 |
| Phrases après permutation | 55,609 % | 0,245650 |
| Phrases nouvelles dans l’ordre réel | 55,646 % | 0,245619 |

Le vrai découpage produit **12,28 phrases fermées** par fenêtre contre 12,30 sous permutation et 8 en découpage fixe. Le dernier token fermé mesure 2,44 lettres en moyenne ; un suffixe reste ouvert dans 25 210 des 43 056 origines ajustables. Il ne s’agit pas d’un coût en bits ni d’une prévision du prochain token. Côté direction, l’écart est de **−0,069 point** face à CUT (IC [−0,166 ; +0,029] point) et **+0,037 point** face à la permutation (IC [−0,073 ; +0,141]). Aucun gain établi.

[Code](../../../research/token_grammar/novelphrase_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures : collision, restitution exacte, absence de réécriture après extension à ancre fixe et invariance au futur. Deux exécutions identiques octet pour octet, réserve fermée.