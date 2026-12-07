# D1-270 COLDVOTE — essai causal face au plafond théorique

[Protocole](../../../research/s3r_d1/PROTOCOL_270_COLDVOTE.md) · [Code](../../../research/token_grammar/coldvote_d1.py) · [Mesures](metrics.json)

Le dictionnaire croise nombre de voix adverses, marge de TWIN et sens annoncé. Il est appris sur les labels passés, avec embargo ; inverser les labels de chaque mois évalué ne modifie pas ses décisions. Témoin à voix retardées de deux semaines, vote majoritaire et TWIN. Deux relectures identiques. Les sorties étant binaires, l’erreur quadratique dans les mesures vaut ici le taux d’erreur brut, et ne mesure aucune calibration.

1 826 jours : dictionnaire causal **54,427 %**, contre **54,521 % TWIN**, et **54,258 %** pour la majorité. Le dictionnaire répare quatre erreurs et abîme cinq décisions justes sur neuf changements. Le témoin retardé ne change rien. Écart −0,093 point contre TWIN (IC95 −0,433 à +0,191). Le plafond conditionnel 70,302 % de COMMONMISS ne s’est pas converti en progrès réel. Pas de nouvelle tentative par optimisation de ces seuils ni réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.coldvote_d1 --out out/d1-270`.
