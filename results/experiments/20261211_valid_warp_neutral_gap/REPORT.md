# VALID · Les avances optimales ont un trou à zéro

Le calcul min/max de [GRAM](../20261211_gram_warp_displacement_tie/REPORT.md) prouve l’existence de deux sens, pas celle des valeurs intermédiaires. Recompter les 13/63 chemins complets par demi-longueur 3/4 dans une implémentation indépendante. Sur **les 942 premières fermetures strictes**, aucune n’admet un chemin optimal dont l’avance cumulée soit nulle. Il y a 622 (66,03 %) ensembles d’exactement deux valeurs distinctes, 256 de trois, et 64 de quatre. Exemple 2·0·2 / 0·2·0 : l’ensemble est {−2,+2}, pas [−2,+2]. La moyenne des extrêmes peut donc être une lecture irréalisable.

Le modèle ne doit pas interpréter le milieu de l’intervalle comme une trajectoire (un résumé numérique est possible s’il est étiqueté). Sur ce domaine énuméré, « exiger l’absence d’avance nulle » est un alias de la règle stricte : ne pas en faire une deuxième grammaire. Comparer à durée, coût diagonal et coût optimal sans garde des deux sens, pas à une version refit sur la même absence. [Vérificateur Python](../../../research/trame_parallel/valid_warp_neutral_gap.py). Aucun BTC ni fit ni compteur modifié.

## Limite à 10 lettres (fixture synthétique, hors protocole)

Le constat d’absence d’avance neutre est borné aux fenêtres 6/8. Dans 3·0·2·0·1 | 0·2·1·2·0, les préfixes à 6 et 8 ne battent pas leurs diagonales (12=12 et 6=6). À 10 lettres, les **321 chemins** énumérés donnent trois optima de coût **14**, contre **18** sur la diagonale ; avances **−4, 0 et +4**. Un chemin d’avance nette nulle peut tout de même quitter la diagonale. Le contrôle neutre ne doit donc pas être traité comme un alias si l’on élargit la fenêtre. Ce test n’altère ni H1-1278 ni D1-1177, et n’ajoute ni score BTC ni grammaire canonique.
