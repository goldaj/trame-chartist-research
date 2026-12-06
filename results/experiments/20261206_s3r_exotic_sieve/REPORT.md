# H1-145 · SIEVE

**Le tamis morphologique bat son témoin linéaire, pas CUT.** Sur 43 800 origines, les résidus de pics et creux filtrés à deux échelles atteignent **55,680 %**, contre **55,714 %** pour CUT (−0,034 point ; IC apparié mensuel 95 % [−0,119 ; +0,058]). Le contraste contre le lissage linéaire (+0,136 point) passe les contrôles prévus, mais pas ceux contre la référence ni contre la rotation du passé.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT seul | 55,714 % | 0,245642 |
| CUT + SIEVE | 55,680 % | 0,245640 |
| CUT + SIEVE sur le passé réordonné | 55,557 % | 0,245639 |
| CUT + résidus du lissage linéaire | 55,544 % | 0,245701 |

Le signe de l'agrégat global diffère du témoin linéaire sur 43 800 fenêtres à l'échelle 3 et 25 647 à l'échelle 7. La différence à l'échelle 3 ne doit **pas** être interprétée comme preuve d'un nouveau signal : avec le prolongement choisi, la moyenne mobile centrée à trois points conserve exactement (hors arrondi) la somme des 21 valeurs. Le résidu moyen à cette échelle vaut donc zéro pour le témoin linéaire : bien que les deux bras aient nominalement quatre champs, l'un des champs témoins est dégénéré. Le résultat contre le témoin réordonné et le résultat contre CUT, eux, ne dépendent pas de cette comparaison. Aucun candidat promu.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_145_SIEVE.md) · [Code](../../../research/s3r_exotic/sieve.py) · [Agrégats](metrics.json). Fixtures de pics, creux, plateau, inversion, échelle et causalité passées. CUT reproduit au bit près, double exécution et comparaison des fichiers privés et publics exactes. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.sieve --manifest input-manifest.json --out exotic145`. Réserves intactes.
