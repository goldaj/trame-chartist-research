# VALID · Le sélecteur causal de la prime GLD ne repère pas les corrections à J+1

Sur **1 096 jours**, TWIN **55,103 %**. Le modèle conditionné aux seules marges fait **54,422 %** (15 corrections, 20 erreurs), celui au contexte GLD **54,818 %** (18/20), et la fusion **54,230 %** (19/27 sur **46** changements). Le témoin exact qui garde le même nombre de changements, dans les mêmes mois et pour le même signe TWIN, atteint au moins la fusion dans **55 %** des permutations théoriques. Les résultats annuels du candidat principal restent sous TWIN. En 2019, le contexte seul gagne +0,765 point, mais le témoin le rejoint avec probabilité 0,106 et le gain s’inverse ensuite.

Les sélecteurs ne voient que les désaccords historiques de dates antérieures avec embargo de vingt jours. Les volumes effectivement déclenchés diffèrent, malgré le quantile TRAIN commun ; l’inférence à budget fixe se fait **séparément contre le témoin** et non par comparaison brute entre bras. Le résultat ne signifie pas que la prime est un mauvais signal dans tous les régimes, mais ne confirme pas une règle de bascule.

Rejeu depuis le checkout TRAME avec PYTHONPATH=. : `python check.py <pilote J+1 prime/check.py> <qualificateur GLD.py> <archive sponsor> <panel clôture privé>`. Aucune réserve ni publication par cas.
