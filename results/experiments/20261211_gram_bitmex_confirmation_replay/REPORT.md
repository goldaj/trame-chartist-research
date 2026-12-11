# Coupe à confirmation BitMEX : fréquente, très variable selon la journée

Rejeu **sans cible** de la [frontière à deuxième flux](../20261211_gram_pending_confirmation/REPORT.md) sur les [six journées BitMEX](../20261211_h1_bitmex_2020_ticker_panel/REPORT.md). Variation du ratio marquage/index, puis variation concordante d'intérêt ouvert entre une et trois minutes plus tard. Ni report des motifs entre jours, ni interpolation des trous. Dernière ligne strictement avant l'origine (<60 s), dernière variation observable par champ ≤15 min. Témoin : retard d'une minute de l'intérêt ouvert, masque strictement commun. Contrôles de préfixe et de causalité ; pas de signal long/short interprété.

Sur **8 616 minutes**, le flux frais ferme **885** tokens et le flux retardé **894**. Dans **345** cas les deux ferment à la même minute, soit 24,06 % des minutes de fermeture observées dans au moins un bras. Le total frais varie de **5 à 236 par jour** : une seule journée riche pourrait dominer un fit. Cette coupe évite la rareté du retour A–B–A, mais ne démontre aucun gain. Pour tout pilote futur : témoin cadence/âge, coupe fixe à contenu égal et pondération des jours, lots distincts des jours utilisés pour décider le mécanisme si possible.

Relancer `python run.py cache-19-21/*.csv.gz cache-20/*.csv.gz`. Aucun prix, résultat par cas ou donnée réservée publié.
