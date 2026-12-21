# Bitstamp minute : huit nouvelles heures d’octobre 2018
 
[Protocole préalable](PROTOCOL.md) · [Code](gate.py) · [Agrégats et SHA-256](aggregate.json).
 
Sur **le 15 octobre 2018, 00:00–08:00 UTC**, les deux requêtes [Bitstamp](https://www.bitstamp.net/api/) donnent 480 minutes et 8 heures sur grilles complètes. Haut, bas, close et volume reconstruits : **8/8** chacun ; signes entre clôtures adjacentes : **7/7**. Open de la première cellule : **7/8** ; open de la première minute à volume strictement positif : **8/8**. Open remplacé par le dernier close : 0/8. Une minute supprimée fait échouer le contrôle de grille.
 
Reproductibilité : conserver les réponses exactes de l’API dans `60.json` et `3600.json` (paramètres au protocole ; exclure la bougie courante), puis exécuter deux fois `python gate.py DOSSIER`. Les deux sorties sont identiques ; aucun prix brut ici. Les tests affirment l’identité des barres téléchargées, pas celle des labels de la banque gelée, ni l’heure de diffusion historique. Fenêtre distincte du 1–5 octobre ; **aucun backtest et aucun gain prédictif**. Huit heures ne suffisent pas à estimer un gain causal. Réserve 2022–2026 fermée.
