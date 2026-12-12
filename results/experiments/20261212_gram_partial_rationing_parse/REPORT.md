# Déclencher le prochain token quand l'information devient suffisante

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. L'ancre est le maximum des taux publiés des titres servis, pas un maximum sur les offres cachées. Le résultat ne tient que sous l'hypothèse explicite que la fraction inconnue peut se répartir librement de part et d'autre de cette ancre.

215 cas entiers non nuls, 755 complétions, 360 résolutions partielles à ancre fixe. Tous satisfont le contrôle : un état certain reste certain et chaque état indéterminé (125 sur 215 dans la grille, pas une fréquence de marché) admet les deux issues. Avec quatre unités toutes refusées sans taux, la lecture est INDÉTERMINÉ, pas NON comme si quatre unités avaient été rattachées à un taux connu hors zone haute. La frontière adaptative compare donc une décision renseignée à une décision non identifiable, au lieu de confondre les deux.

Deux flux synthétiques de neuf événements à histogramme identique (6 indéterminés, 2 OUI, 1 NON) émettent aux rangs **3,4,7,8** et **2,3,6,7**, contre **3,6,9** en découpe fixe. Les fragments encore ouverts (un et deux événements) restent ouverts et n'influencent pas rétroactivement les mots. L'expiration après trois enchères est une hypothèse de segmentation, pas une règle d'imputation. Un futur essai devrait comparer avec témoin de même durée/cadence et avec la version qui conserve INDÉTERMINÉ sans parseur.

Construction synthétique uniquement : ni cible BTC ni score, aucune mise à jour du registre des grammaires testées sur marché.
