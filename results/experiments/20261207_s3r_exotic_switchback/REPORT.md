# H1-332 SWITCHBACK — trois lexiques horaires selon le régime journalier

[Protocole](../../../research/s3r_exotic/PROTOCOL_332_SWITCHBACK.md) · [Code](../../../research/token_grammar/switchback_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-255 : huit champs fins/natifs routés selon trois états D1 (11 327/15 291/17 182 origines), quatre variables D1 inchangées. Témoins : lexique à état retardé de 7 jours, concaténation simple et dupliquée, trois échelles séparées. Fixtures vérifiant routage, chronologie et alias ; deux exécutions identiques, décisions comprises.

Sur 43 800 origines, **55,640 %** contre **55,714 % CUT**, **55,720 %** concaténation, **55,684 %** témoin retardé. 1 692 décisions différentes de CUT. Écart vs CUT −0,074 point (IC95 −0,253 à +0,111), vs retard −0,044 point (−0,146 à +0,061). Le Brier légèrement meilleur qu'au départ est également atteint avec le retard ; pas de gain directionnel attribué à la synchronisation. Ni promotion ni ouverture des réserves.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.switchback_h1 --out out/h1-332`.
