# GRAM · L’aire terminale ne remplace pas le token d’aire déjà émis

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes et exemple](metrics.json)

Sur 46 656 chemins synthétiques, 9 788 déclenchent ; 9 528 émettent avant le sixième pas. Parmi les émissions, dans **8 332** cas le dernier préfixe n’atteint plus le seuil, et dans **1 208** cas sa polarité s’oppose à celle de la lettre passée. Même des rendements tous négatifs peuvent produire cette opposition lorsque le pic d’activité est situé au début : le signe de l’aire n’est pas celui du prix.

Au même front, les désaccords stricts sont rares avec la covariance instantanée (140) et fréquents avec la rotation des volumes (5 936). Le renversement complet inverse exactement le signe de l’aire terminale ; pourtant il change l’admissibilité du front dans 13 344 chemins, ou le moment d’émission pour 1 992 chemins admis dans les deux sens. La symétrie de fenêtre ne se transfère donc pas à un premier franchissement.

Pour traiter un token comme causal, conserver l’instant et la valeur d’émission, même si les barres ultérieures feraient disparaître le seuil. Toute confirmation tardive constitue un nouveau token, pas une correction rétrospective. Fixtures purement synthétiques et aucune prédiction de marché.
