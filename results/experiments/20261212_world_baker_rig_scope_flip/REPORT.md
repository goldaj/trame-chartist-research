# Forage : un changement de périmètre inverse le signal en mai 2019

Source potentielle pour le bloc pétrole, différente des suspensions de production BSEE. Baker Hughes compte les installations de forage actives, pas les volumes produits ni le prix du Brent. Le [communiqué du 7 juin 2019](https://investors.bakerhughes.com/news/press-releases/news-details/2019/Baker-Hughes-a-GE-company-Announces-May-2019-Rig-Counts-06-07-2019/default.aspx) contient le périmètre, le tableau et l’ajout de **84 installations ukrainiennes** à l’Europe. Le [producteur précise](https://rigcount.bakerhughes.com/intl-rig-count/) que l’historique n’est pas retraité.

| Agrégat | Avril 2019 | Mai publié | Mai sans les 84 ajoutées | Variation brute → périmètre constant |
|---|---:|---:|---:|---:|
| International, hors US/Canada | 1 062 | 1 126 | 1 042 | +6,03 % → −1,88 % |
| Monde | 2 140 | 2 182 | 2 098 | +1,96 % → −1,96 % |
| Europe | 98 | 186 | 102 | +89,80 % → +4,08 % |

Calcul par ligne : `100 * (mai / avril - 1)` ; correction de périmètre `100 * ((mai - 84) / avril - 1)`. Le montant de correction est explicitement donné à la sortie du bulletin, pas imputé par une révision ultérieure. Le champ brut garde son sens dans le nouveau périmètre ; la différence intermensuelle change de signe en international et dans le monde. Ne pas injecter ces valeurs à la fin de mai.

L’[annonce pour juin 2019](https://investors.bakerhughes.com/news/press-releases/news-details/2019/Baker-Hughes-a-GE-company-Announces-June-2019-Rig-Counts-07-03-2019/default.aspx) est datée du **mercredi 3 juillet**, et celle [pour août 2019](https://investors.bakerhughes.com/news/press-releases/news-details/2019/Baker-Hughes-a-GE-company-Announces-August-2019-Rig-Counts-09-09-2019/default.aspx) du **lundi 9 septembre**. Un calendrier « premier vendredi » réécrirait ces deux sorties. Construire l’horloge mois par mois avec les communiqués d’époque ; heure non démontrée, passer au lendemain à 06 h UTC. Ne pas confondre avec l’horloge nord-américaine hebdomadaire décrite séparément dans les [FAQ](https://rigcount.bakerhughes.com/rig-count-faqs).

Pour un test ultérieur : valeurs à périmètre constant, indicateur de changement de couverture séparé, date seule comme témoin, pas d’agrégat mondial et de ses composantes traités comme indépendants. D’abord l’inventaire des éditions couvrant la période 2017–21 ; pas de score tant que l’horloge et la couverture ne sont pas prouvées. Cette note n’est ni une mesure de production effective ni un résultat TRAME.