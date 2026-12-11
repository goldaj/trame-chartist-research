# GRAM · Les deux voix accélèrent, leur alternance commune reste bloquée

Chaque lettre a deux bits : signe et force relative. À chaque préfixe, compter la plus longue sous-suite alternante dans chaque voix séparée et dans les deux à la fois (indices communs). La sous-suite conjointe reste dans une paire de lettres complémentaires, donc son maximum est le maximum des deux paires disjointes après filtrage de l'autre. Fermer au premier préfixe 4–8 où **les deux longueurs marginales augmentent, mais pas la conjointe**.

## Synthétique

65 536 mots, **16 368 fermetures (24,98 %)** : 2 048/3 072/3 584/3 808/3 856 aux longueurs 4–8. `00000213` ferme à huit : longueurs (signe,force,conjointe) de (3,2,2) à (4,3,2), alors que `00000132`, même histogramme, ne ferme pas. L'une des deux familles complémentaires rattrape l'autre sans augmenter le maximum.

Témoins préspécifiés : doubler le mouvement marginal sans condition conjointe, autoriser une seule hausse marginale, prendre l'augmentation conjointe seule, et comparer durée seule sur le même masque. Vérifier si le signal ne tient qu'aux deux dernières lettres complémentaires ou à l'état de la paire dominante. Un futur port à deux marchés doit être causal et ne pas traiter le volume manquant comme zéro. Aucun fit marché. Deux sorties identiques.

[Code](../../../research/trame_parallel/gram_marginal_alternation_joint_stall.py) · [Métriques](metrics.json).
