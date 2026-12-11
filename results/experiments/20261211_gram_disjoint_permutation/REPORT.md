# GRAM — Transpositions de supports disjoints

Deux relectures identiques de 19 683 mots ternaires. **1 740 clôtures (8,84 %)** : 648 à longueur 5, 468 à 7 et 624 à 9. Aucun des deux produits ne retourne à l’identité aux longueurs examinées (parité impaire). Les actions commutatives de contrôle produisent des états identiques dans les deux ordres ; aucune frontière ne disparaît sous les trois extensions constantes testées.

Contre-exemple : `000001022` ferme, `000001202` ne ferme pas. Les extrémités, l’histogramme, la durée et les deux cardinalités de support sont identiques. La lecture chronologique échange les cases 0 et 2 dans les deux mots ; la lecture pair/impair échange 1 et 3 dans le premier, mais 0 et 2 dans le second. Le contrôle doit garder la transposition chronologique et tester si la condition de disjonction ajoute quelque chose à la seule double transposition. Aucun marché, pas de nouveau décompte au stade de la fixture.

Reproduction : `node research/trame_parallel/gram_disjoint_permutation.js`.
