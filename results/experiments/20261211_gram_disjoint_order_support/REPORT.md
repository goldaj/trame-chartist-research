# GRAM · La séparation des trajectoires ordinales demande assez de rangs

Sur **16 384 mots de sept observations à quatre rangs**, 5 536 possèdent une montée et une descente ordinales de longueur au moins trois. Dans **aucun** mot, leurs ensembles de dates optimales ne se séparent au premier préfixe admissible. Cette version courte et grossière ne sert pas de frontière.

Avec douze observations et une gamme plus fine, deux chemins aux mêmes valeurs et mêmes longueurs finales de montée et descente optimales (6/5) se distinguent : l’un ferme au pas neuf, l’autre jamais. L’exemple fin a été cherché après le résultat nul grossier pour séparer dégénérescence locale et impossibilité générale ; aucune fréquence de marché n'en découle. Le mécanisme est invariant sous transformation croissante testée et le suffixe ne déplace pas une fermeture émise. Avant marché, préqualifier le support fin et comparer à une fenêtre fixe.

Deux lectures via le même JavaScript ; reproductible par `node research/trame_parallel/gram_disjoint_order_support.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).