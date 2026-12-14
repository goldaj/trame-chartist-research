# GRAM — le plateau négocié et la pause n'ouvrent pas la même frontière

Motifs `UUFDD` et `DDFUU` : la frontière se ferme à la deuxième variation opposée, seulement si le plateau central est un symbole actif F. Une minute I avance l'âge de disponibilité, pas la séquence active ; une minute absente ? rompt le motif. Ne pas utiliser cette grammaire pour attribuer un côté de transaction à une variation de prix.

Sur **17 496** insertions de pause synthétiques, aucune modification du signe ou de la position **en temps actif**. Remplacer la pause par F fabrique une frontière dans 216 cas et en supprime dans 216 ; dans 216 cas une vraie lacune fait disparaître un motif qui aurait traversé la zone non observée. Par exemple `UUUUUDD` ne ferme pas ; insérer I avant les deux baisses ne change rien sous le décodage correct, mais le motif devient artificiellement `UUFDD` si I est lu comme F.

L'horloge UTC ne demeure pas identique : une pause augmente l'âge de l'information, distinct de sa position active. Étape suivante : contrôler des durées égales et un panier à même masque, et tester le témoin qui confond les deux types de minutes plates. Cette syntaxe pilote ne garantit ni couverture ni prévision. Reproduction : `python gram_typed_neutral_stutter.py`. Aucun prix, modèle ni accès à la réserve.
