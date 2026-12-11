# Kraken J+1 : l'accord entre variantes ne trie pas les bonnes corrections

Rejeu exact des variantes gelées du [pilote Kraken](../20261211_d1_kraken_basis_pilot/REPORT.md), sans ajustement, mêmes 91 jours. Les trois variantes corrigent au moins une fois **18 des 38 erreurs TWIN**, dont seulement 3 erreurs corrigées par les trois. La variante retardée ajoute une seule correction non couverte par les deux autres. Sélectionner toujours le bon bras en connaissant déjà la cible donnerait un plafond de 78,00 % sur ce petit lot, **pas une prévision**.

Test descriptif post hoc d'un critère observable : ne changer TWIN que lorsque les deux bras non retardés sont d'accord. **6 corrections et 7 erreurs ajoutées : 57,15 %**, sous TWIN 58,21 %. Exiger l'accord des trois donne 3 corrections, 4 erreurs, **57,10 %**. La diversité des erreurs ne suffit pas : le consensus ne sélectionne pas mieux que TWIN ici. Aucun choix de règle n'est promu sur ces mêmes labels. Archives et bornes intactes.

Rejouer `python audit.py <run.py du pilote> july aug-dec` à la racine du dépôt, entrées [du pilote](../20261211_d1_kraken_basis_pilot/REPORT.md). Aucun score individuel, aucune série de prix publiée.
