# WORLD · Nasdaq 100 et Composite : aucun gain de grammaire sur dates communes

Les exports de clôture [NDX](https://indexes.nasdaq.com/Index/History/NDX) et [COMP](https://indexes.nasdaq.com/Index/History/COMP) donnent **4 532** et **4 530** niveaux positifs, dont **4 530** séances communes. Les lignes zéro (une et neuf) ne sont pas des prix. Deux séances NDX sans prix positif COMP font retirer **22 fenêtres de train long** lorsqu'on exige onze transitions continûment appariées. Aucune séance du test commun n'est imputée.

| Cible (756 séances 2019–21) | Simple long → boucle stricte | Simple récent → boucle stricte |
|---|---:|---:|
| Nasdaq 100 | 49,111 → 48,527 % | 49,415 → 49,574 % |
| Nasdaq Composite | 49,110 → 49,702 % | 50,589 → 49,631 % |
| Ratio Nasdaq 100/Composite | 48,507 → 48,225 % | 50,928 → 51,029 % |

Le modèle récent du ratio atteint 52,50 % en 2021 avant grammaire, puis 51,81 % avec la boucle stricte. La boucle libre NDX récente atteint 52,70 % en 2021 contre 52,11 % pour les rendements seuls, mais son IC95 de comparaison [−1,516 ; +2,716] ne valide rien. Même support, même apprentissage par période et aucun choix de résultat après coup. Le contrôle par dates communes change le résultat COMP du train long : ce que l'on attribuait naïvement au volume est sensible aux fenêtres réellement admises. Pas de transfert BTC, de conclusion financière ni d’accès à la réserve ; aucun prix ou résultat par séance publié.
