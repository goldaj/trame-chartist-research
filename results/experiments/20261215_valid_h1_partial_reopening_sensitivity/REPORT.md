# VALID H+1 — Trois heures de reprise affectent les probabilités, très peu les décisions

Retirer les trois premières bougies nominalement normales [après les reprises Binance](../20261215_world_binance_shared_gap_replay/REPORT.md) rend quatre fenêtres incomplètes au premier semestre et deux au second. Aucun cas de prévision n’est supprimé : CUT remplace le bras quand sa fenêtre manque.

| Bras principal | Probabilités modifiées (S1 / S2) | Décisions modifiées (S1 / S2) | BA avant → après (S1 / S2) |
|---|---:|---:|---|
| Acheteurs ETH/BTC | 884 / 1 085 | 4 / 3 | 52,87→52,83 % / 54,19→54,21 % |
| Écart acheteur PAXG–BTC | 1 251 / 857 | 2 / 3 | 53,02→53,06 % / 54,38→54,45 % |

Une décision par bras et semestre se modifie directement sur une fenêtre devenue manquante. Les autres bascules (une à trois) surviennent sur des fenêtres toujours valides, car les compteurs d’apprentissage ont mémorisé moins d’observations. Les différences de probabilité sont comptées au seuil 1e-12, pas leur importance ; le Brier change au plus de 0,000011. **Les conclusions directionnelles restent les mêmes.** Il s’agit d’un masque de sensibilité, pas d’une preuve d’absence d’activité sur toute l’heure ni d’une correction du contenu des archives.

Parents et checksums vérifiés, mêmes seuils et origines, aucun accès à la réserve. Rejeu sous verrou VALID et un fil, avec `python check.py base.py dossier_ETH dossier_PAXG dossier_BTC pilote_ETH.py pilote_PAXG.py` depuis la racine des données TRAME (`PYTHONPATH=.`). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
