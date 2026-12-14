# Les 60,064 % J+1 restent un résultat de sous-lot

Le [décodeur gelé](../20261214_d1_market_state_markov_decoder/FREEZE.md) reproduit exactement **60,064 % sur 148 jours** et **56,304 % sur le semestre**. Sur les 148 jours, l’intervalle central 95 % avec blocs de 7 jours est **52,34–67,83 %**, borne basse unilatérale **53,67 %** ; avec 14 jours, **52,31–67,72 %**, borne unilatérale **53,72 %**. L'avantage sur TWIN n'est pas établi (**−6,32 à +9,98 points** par blocs de 7 jours), ni l'avantage sur les seules fréquences BTC (**−8,70 à +9,90 points**).

Sur le semestre entier, la borne basse unilatérale est **50,23 %** (blocs de 7 jours) ou **50,61 %** (14 jours), toujours très loin des 60 %. Ce calcul rééchantillonne les mêmes jours ; ce n’est pas une confirmation indépendante. Pas de modification du candidat.

**Collecte :** un ZIP ETH/USDT de juillet 2021 est présent dans le cache d'un autre essai et son SHA-256 concorde avec le fichier de contrôle. Il n'a pas été ajouté à ce rejeu ; un prochain test peut vérifier chaque ligne et scorer ce mois omis avec le modèle inchangé. Cela améliorerait la couverture réelle, pas l’indépendance historique sans vérifier les usages antérieurs. Réserve fermée, [métriques](metrics.json), aucune sortie par cas.
