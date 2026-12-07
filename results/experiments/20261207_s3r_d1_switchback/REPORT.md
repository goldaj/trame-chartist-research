# D1-255 SWITCHBACK — un lexique qui change selon la semaine

[Protocole](../../../research/s3r_d1/PROTOCOL_255_SWITCHBACK.md) · [Code](../../../research/token_grammar/switchback_d1.py) · [Mesures](metrics.json)

Le token conserve les mêmes ratios mais oriente les huit champs fins/natifs vers un lexique différent selon trois états hebdomadaires, couverts sur 508/420/898 origines. Test synthétique à formes fines identiques, routées vers des colonnes distinctes selon le régime. Causalité, trous, semaines UTC closes et alias de largeur vérifiés. Deux exécutions identiques, y compris les décisions locales.

1 826 origines communes : **53,953 %**, contre **54,521 % TWIN**, **53,817 %** avec la concaténation simple et **53,902 %** avec le régime retardé de deux semaines. 285 décisions modifiées. Delta contre TWIN −0,568 point (IC95 −2,243 à +1,136), contre le témoin décalé +0,051 point (IC95 −1,314 à +1,430). Le régime situé au bon moment n’apporte pas un gain démontré. Pas de promotion, de réglage a posteriori ni de réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.switchback_d1 --out out/d1-255`.
