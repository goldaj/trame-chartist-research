# D1-268 LEADSWAP — savoir quelle place précède l’autre

[Protocole](../../../research/s3r_d1/PROTOCOL_268_LEADSWAP.md) · [Code](../../../research/token_grammar/leadswap_d1.py) · [Mesures](metrics.json)

Deux séries horaires, Bitstamp BTCUSD et Binance BTCUSDT, comparées en rapports sans mélange de notionnels. Les différences des concordances à un pas sont divisées par deux pour borner les champs à [−1,+1]. Les fixtures distinguent l’impulsion retardée et inversent le signe d’avance si on échange les places. Fenêtres communes : 1 532 valides, 1 403 ajustables, 1 826 évaluées avec fallback TWIN. Deux relectures identiques.

**54,317 %** contre **54,521 % TWIN**, 55,054 % au témoin à rotation de six heures, 53,283 % au témoin retardé d’un jour. 13 décisions changées. La rotation ne démontre ni mécanisme ni gain qualifié ; elle a un Brier plus mauvais que TWIN. Delta contre TWIN −0,203 point (IC95 −0,652 à +0,236). Le token bat le témoin quotidien retardé mais pas la rotation ni le repère. Pas de preuve de latence ou d’avance exploitable à l’intérieur de l’heure. Aucun réglage, réserve ou promotion.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.leadswap_d1 --out out/d1-268`.
