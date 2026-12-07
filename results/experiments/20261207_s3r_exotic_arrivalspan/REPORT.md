# H1-393 ARRIVALSPAN — 72 693 hauteurs, seulement 2019–2020

[Protocole](../../../research/s3r_exotic/PROTOCOL_393_ARRIVALSPAN.md) · [Code](../../../research/token_grammar/arrivalspan_h1.py) · [Mesures](metrics.json)

Le [journal ZMQ d'époque](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/0xb10c_memo-old.csv), 6 324 291 octets, correspond au blob épinglé. **72 693** hauteurs distinctes, **13** hauteurs manquantes, aucun doublon de hauteur, retour temporel détecté ou intervalle supérieur à 3 h entre deux hauteurs adjacentes. Couverture : **11 juillet 2019–19 novembre 2020**. Le plus long tronçon répondant au filtre va du 13 janvier au 30 octobre 2020 (42 123 hauteurs). Ce constat ne donne pas la couverture 2017–21 et ne prouve pas que l'observateur a enregistré toutes les réorganisations ou la première réception mondiale.

Avant toute expérience de marché, utiliser toutes les fenêtres éligibles du journal, exclure les fragments qui traversent les trous avec un masque commun, geler validation et témoins appariés par durée. Ne pas sélectionner le plus long tronçon après score ni appeler ce sous-échantillon confirmation indépendante. Un seul GET, trois fixtures, deux relectures exactes, aucune donnée de marché ni réserve ouverte.
