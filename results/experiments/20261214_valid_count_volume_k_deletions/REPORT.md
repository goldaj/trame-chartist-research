# VALID · Deux marges suffisent à certifier le conflit après k retraits

Sur **139 968 préfixes pondérés par leurs prolongements**, l’énumération des suppressions confirme le certificat exact pour k=1,2,3. Dans cette petite grille 150 cas tiennent après un retrait, aucun après deux. Ce dernier constat n’est pas général : avec quatre ventes de taille 7 et sept achats de taille 1, le conflit tient après n’importe quels deux retraits, mais enlever trois achats annule le signe du nombre.

Pour le nombre, le pire cas consiste à retirer jusqu’à k transactions dans le sens majoritaire ; pour le volume, les k plus grandes transactions dans le sens net de volume. Ces deux pires cas n’ont pas besoin d’être le même sous-ensemble : une seule marge échouée suffit à produire un contre-exemple à une exigence universelle. La règle est une mesure de robustesse à la même frontière, pas un score ni une reconstruction de ce qui aurait été reçu à une autre date.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
