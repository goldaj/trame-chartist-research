# Certificat sous suppression : presque une barrière d’amplitude

L’hypothèse est infirmée sur les 6 561 mots ternaires de huit pas. 2 640 clôtures (40,24 %), **aucune** direction différente de la somme au même instant, aucun groupe contradictoire parmi les 24 classes fermées (instant, histogramme), aucune modification après permutation des deux premiers pas. Le certificat retarde le premier passage brut de 1,80 pas en moyenne sur les seuls cas certifiés. Les 7 920 tests d’ajout de suffixe conservent la clôture.

**Ce que la règle fait vraiment.** Comparaison ajoutée après lecture des résultats : le premier passage brut de ±3 clôt 2 700 mots, le filtre en refuse 60 (2,22 %). Preuve de la réduction : pour une clôture positive, supprimer le premier pas positif interdit tout premier passage positif avant que le cumul original atteigne +3 ; symétriquement pour le côté négatif. Au premier passage de ±3, le cumul orienté de chaque version amputée vaut au moins 2 : chacune a nécessairement déjà enregistré l’une des deux directions. Si l’une contredit les autres, allonger le mot ne peut effacer ce conflit. Le certificat est donc exactement une barrière ±3 avec veto sur certains chemins, et le sens émis est celui de la somme à la clôture. L’assertion de cette identité passe sur les 6 561 mots.

**Décision :** ne pas présenter cette règle comme un nouveau signal directionnel. Si le veto est ultérieurement testé sur le marché, mesurer seulement la valeur marginale du veto face à la barrière ±3 à cadence et support appariés. Ici aucun BTC, aucune évaluation de prévision, aucune réserve ouverte.

Rejeu : `python check.py`.
