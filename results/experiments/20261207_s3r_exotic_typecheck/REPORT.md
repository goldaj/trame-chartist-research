# H1-413 TYPECHECK — deux garde-fous pour les nouvelles grammaires

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/typecheck_h1.py) · [Agrégats](metrics.json) · [Guide](../../../research/token_grammar/GUIDE_BONNE_GRAMMAIRE_20261207.md)

**Substitution.** 48 exemples TRAIN et 48 TEST, surfaces entièrement disjointes. Deux fragments peuvent avoir des amplitudes différentes et le même type structurel : le signe de leur excursion maximale. Dans ce monde de construction où le label dépend de l'ordre des deux types, l'apprentissage par transitions typées voit **48/48** configurations à son niveau et obtient **100 %** équilibré. Le dictionnaire d'identités exactes voit 0/48 et le sac de types perd l'ordre : **50 %** chacun. Dans le monde nul équilibré de 96 évaluations, les trois modèles obtiennent **50 %**. Ce test montre qu'une règle peut se réutiliser sans mémoriser les surfaces ; le monde synthétique encode par construction la règle vraie.

**Fermeture antidatée.** Deux futurs différents après le même préfixe donnent un état OUVERT identique : **50 %**. Un encodeur volontairement fautif réinjecte la terminaison et affiche **100 %** sur les mêmes deux types de cas répétés ; le test d'invariance au futur le rejette. Ce second test est un contre-exemple de causalité, pas une validation hors échantillon.

Deux exécutions identiques, seed 20261207. Pas de score de marché, pas de prix ni de réserve. Commande : `python research/token_grammar/typecheck_h1.py exotic413/metrics.json` (créer auparavant le répertoire `exotic413`). La prochaine application utile est de lier ces tests à un encodage réel, plutôt que d'ajuster les poids de FACTORTOKEN sur la même cohorte.
