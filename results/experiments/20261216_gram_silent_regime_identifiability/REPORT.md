# GRAM — L'oracle peut faire 80 % sans que l'historique soit exploitable
Dans cette fixture exactement énumérée, l'oracle qui voit le régime courant atteint toujours **80 %**. Le meilleur routeur causal, qui connaît même le mécanisme de génération, obtient avec huit clôtures : **78,00 %** si le régime ne change jamais, **70,30 %** si le risque de bascule est 5 %, **60,80 %** à 20 %, **53,60 %** à 40 %, et **50,00 %** à 50 %. Au dernier niveau, le régime est tiré à neuf à chaque pas : aucun historique ne peut réduire l'incertitude.

À 20 %, passer d'une clôture à huit réduit le Brier de **0,23834 à 0,23612**, sans changer **60,80 %** de direction. Le calcul est équilibré par symétrie des régimes et des émissions. Les résultats sont synthétiques, pas des limites estimées sur le BTC, ni une hypothèse sur son rythme réel de transition.

Conséquence testable : chiffrer l'écart de performance lors des périodes réellement stables, comparer le sélecteur au simple dernier verdict connu, puis chercher une observation nouvelle si le gain vient seulement des probabilités. Ne pas utiliser un haut plafond oracle comme preuve que les régimes sont reconnaissables en amont.

[Protocole avant calcul](PROTOCOL.md) · [Calcul exact](check.js) · [Les 25 cellules](results.json).
