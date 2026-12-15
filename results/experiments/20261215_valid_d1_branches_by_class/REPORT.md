# VALID · Trois variantes de retour ne constituent pas trois experts diversifiés

À J+1 (1 826 jours), TWIN fait **54,521 %**. Un oracle connaissant chaque réponse, et pouvant changer à chaque origine entre TWIN, présence, nombre des retours et durée d’occupation, atteint **59,318 %**, 88 erreurs TWIN réparables. Il n’atteint pas 60 % même en connaissant les réponses. Les plafonds des trois variantes seules avec TWIN sont **58,877 / 58,640 / 58,699 %**. En retirant le nombre des retours, plafond inchangé ; en retirant l’occupation, 59,258 % ; en retirant la présence, 58,699 %.

Les permutations groupées conjointes (mois, côté de TWIN) retrouvent ou dépassent l’oracle réel **219 fois sur 512** ; médiane 59,250 %, intervalle descriptif central [58,656 ; 59,894]. À ce budget de désaccords, rien n’indique que les nouvelles variantes placent leurs désaccords sur les erreurs TWIN plus souvent que le témoin. Aucun routeur entraîné, aucun nouveau fit optimisé ; le replay reproduit les experts déjà gelés. Ces plafonds ne sont pas les chiffres du menu large. Les détails par année/côté figurent dans metrics.json.

Rejouer depuis la racine du corpus avec `PYTHONPATH=. python check.py ../20261215_d1_rearmed_return_counts/check.py ../20261215_d1_signed_run_normal_form/check.py ../20261215_d1_extrema_timestamps/check.py`. Réserve 2022–26 fermée, aucune sortie individuelle publiée.
