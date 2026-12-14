# Verrou de parités à J+1 : fréquent mais mal orienté

Sur **356 origines** Binance 2021, TWIN **55,959 %**. La clôture emboîtée émet 137 tokens (38,5 %), l'opposée 146 (41,0 %), seulement 20 en commun (7,60 % de leur union). L'émission a bien lieu et les frontières diffèrent, mais **le vote emboîté tombe à 52,574 %**, 28 réparations et 40 dégâts, IC95 % du différentiel [−7,314 ; +0,715] points. L'opposé : 51,724 %. À masque emboîté identique, la variation des 2 h terminales donne 53,922 % et le cumul 22 h 50,900 %. Pas de gain validé, pas de réajustement sur ces jours.

Plafond du masque sur la référence globale 1 826 jours, si toutes les erreurs activées sont réparées et TWIN est conservé ailleurs : 57,572 % emboîté / 57,851 % opposé (bornes distinctes, pas l'oracle de l'union). L'horloge UTC avec marge 1 h et 23 clôtures consécutives, les empreintes, et les fixtures miroir, append et collision de bigrammes ont passé. Pas d'entraînement, d'accès à la réserve ni de sorties unitaires publiées.

Reproduction avec NumPy : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python d1_parity_mirror_latch_pilot.py TWIN.npz DOSSIER_ARCHIVES_BINANCE [ARCHIVES_COMPLÉMENTAIRES]`. La dépendance incluse correspond au [test de structure GRAM](../../20261214_gram_parity_mirror_latch/REPORT.md), sans résultat marché préalable.
