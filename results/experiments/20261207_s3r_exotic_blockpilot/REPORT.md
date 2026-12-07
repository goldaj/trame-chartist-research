# H1-392 BLOCKPILOT — six blocs ne durent pas toujours une heure

[Protocole](../../../research/s3r_exotic/PROTOCOL_392_BLOCKPILOT.md) · [Code](../../../research/token_grammar/blockpilot_h1.py) · [Mesures](metrics.json)

[Tranche KIT 1](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/KIT_monitor1.csv#L187900-L188019) et [KIT 2](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/KIT_monitor2.csv#L189423-L189542) : 119 hauteurs et hashes communs, aucun trou dans l'intersection. Écart maximum entre observateurs de 51 ms dans ces seules tranches. Les 19 segments complets et non chevauchants de six **nouveaux** blocs durent de **24,8 à 111,0 min**, médiane **57,1 min** ; dix sont plus courts qu'une heure, neuf plus longs. Les bornes partagent une hauteur de référence, pas les six intervalles.

Trois fixtures, dont une suppression de hauteur et la modification d'un bloc ultérieur ; deux relectures identiques. Qualification locale autour d'un seul halving, pas de promesse de couverture, pas de prix BTC ni de score. Pour un vrai backtest, mesurer la couverture sur des périodes distinctes et comparer les segments observés aux segments appariés par durée à calendrier fixe. Ne pas traiter des lignes de blocs main-chain rétrospectives comme des alertes de réorganisation. Réserve fermée.
