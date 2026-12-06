# H1-173 · TUPLET

Sur 43 800 origines, **55,600 %** pour la surprise du signe final dans le langage de l'heure, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,240 ; 0,015] point). Nombre d'années devant CUT : 1 ; 782 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Mot local de longueur 2 | 55,600 % | 0,245642 |
| Symboles précédents décalés | 55,609 % | 0,245640 |
| Contexte d'un symbole | 55,607 % | 0,245631 |

Le dernier signe est déjà observé à l'origine. Il ne contribue pas aux compteurs de sa propre transition. La fixture montre deux passés modifiant la surprise avec dernier contexte et signe identiques. Tests de jointure, échelle et mutation future, replay bit à bit. Aucun détail individuel publié, aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_173_TUPLET.md) · [Code](../../../research/s3r_exotic/tuplet.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.tuplet --manifest input-manifest.json --out exotic173`. Reconstituer auparavant CUT H1-54.
