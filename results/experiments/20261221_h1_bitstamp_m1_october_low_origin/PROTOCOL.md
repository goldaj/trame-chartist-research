# Bas divergent : rôle éventuel des minutes sans volume
 
Contrôle diagnostique sur les trois dates déjà gelées [8/22/29 octobre](../20261221_h1_bitstamp_m1_october_mondays/REPORT.md), sans appel, dans le cache exact (SHA-256 du rapport). Hypothèse : une minute synthétique sans volume peut porter le bas qui n’existe pas dans l’heure native. Ne pas modifier le protocole précédent ni les labels.
 
Parmi les 48 heures, comparer le minimum de toutes les minutes au minimum des seules minutes à volume positif, et au minimum des clôtures minute (témoin non équivalent). Attribuer le minimum tous volumes aux groupes zéro/positif/mixte. Même contrôle sur les hauts comme négatif (pas d’ajustement si le bas seul diverge). Pour le bas divergent, publier heure UTC et présence de volume positif, résultat des trois comparaisons, sans publier de prix. Vérifier la concordance sur les heures initialement intactes : une correction locale qui en abîme d’autres ne justifie pas une règle universelle. Deux lectures cache identiques, un CPU, ≤60 s, pas de seed.
 
Si le décalage se résout en excluant les minutes sans échange, il s’agit d’une explication compatible avec les observations, pas d’une preuve du mécanisme interne de Bitstamp. Fenêtre distincte ultérieure nécessaire avant changement de convention. Pas de score, de données de réserve ou de modification d’historique.
