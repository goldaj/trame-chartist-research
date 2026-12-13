# VALID · Les dates réelles couvrent-elles plus d'erreurs que des dates comparables ?

Même nombre de cas par mois, jour de semaine et (H+1) heure UTC, hors faible marge. Mesure : points de précision équilibrée que donneraient les erreurs couvertes **si toutes étaient corrigées sans dommage**. Chaque témoin retient les dates sans consulter le sens réel du BTC.

| Horizon | Cas appariés par tirage | Erreurs observées | Masse réelle | Médiane des 999 témoins [5 ; 95 %] | Témoins ≥ réel |
|---|---:|---:|---:|---:|---:|
| H+1 | 1 624 h | 747 | 8,541 pts | 8,600 [8,321 ; 8,898] | 63,6 % |
| J+1 | 119 j | 47 | 12,878 pts | 14,536 [12,635 ; 16,408] | 93,6 % |

**Même à taille égale, les deux fenêtres d'information ne couvrent pas davantage d'erreurs que les témoins typiques.** Le plafonnement théorique des erreurs candidates reste haut parce que le masque s'applique souvent, pas parce qu'il se concentre sur le biais du repère. Ce n'est pas une p-value causale : les voisins d'un même communiqué se suivent dans le masque réel, ce que le tirage local ne reproduit pas. À H+1, 60 heures sont imposées dans des strates saturées ; le témoin ne peut pas les déplacer. À J+1 aucun cas imposé. Résultat descriptif sur 2021 seulement, ni nouveau modèle ni 60 % atteint.

Les **747/47** erreurs et les **1 624/119** cas reproduisent exactement les deux diagnostics antérieurs. Empreintes gelées, deux exécutions identiques, aucun détail individuel ni réserve lisible. `OPENBLAS_NUM_THREADS=1 python run.py dossier_archives_ETHBTC archive_reference.npz index_tic.json H1` (ou `J1`). [Protocole](PROTOCOL.md) · [Code](run.py) · [H+1](h1.json) · [J+1](j1.json).