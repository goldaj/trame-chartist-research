# H1-318 LONGHOUR : la persistance du flux ne se transfère pas à H+1

[Protocole](../../../research/s3r_exotic/PROTOCOL_318_LONGHOUR.md) gelé à `da0e3f0ded19bbb9a180b3fb65050fc560a57fc9` ; huit champs horaires LONGRUN conservés, sans aucun label ou score D1. 37 434 heures éligibles, 36 415 ajustées sur 43 800 origines Bitstamp 2017–21 ; CUT inchangé ailleurs, embargo 20 heures. Toutes les mesures Binance se terminent au plus tard une heure avant la décision.

**55,669 %** contre **55,714 % CUT**, 55,653 % après permutation et 55,658 % avec deux heures de recul dans chaque session. 135 décisions changées. IC95 % apparié vs CUT [−0,101 ; +0,004] point. Brier 0,245652 contre 0,245642 ; aucun gain. Le résultat ne généralise pas aux rafales au sein des bougies : aucun fichier d’exécutions n’est utilisé.

`python -m research.s3r_exotic.longhour_h1_318 --out exotic318` ; deux replays CPU identiques. Paires temporelles et cache vérifiés ; échelle, poids, trou et causalité en fixture. Aucun vecteur individuel publié ni réserve ouverte.
