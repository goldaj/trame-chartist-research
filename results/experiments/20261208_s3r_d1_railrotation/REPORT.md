# D1-590 RAILROTATION : le différentiel annuel peut bouger sans rotation du fret

Idée : mesurer la part des conteneurs et remorques intermodaux dans le trafic ferroviaire américain publié par l'AAR, en complément des indicateurs de marché. Les quatre éditions auditées réconcilient le total national et ses deux composantes. Les données canadiennes, mexicaines, mensuelles et cumulées depuis janvier ne sont pas incluses.

| Semaine | Édition repérée | Part intermodale | Écart des taux annuels intermodal − wagons | Origine UTC D1 prudente |
|---|---|---:|---:|---|
| 3 avril 2021 | [PDF daté dans le chemin](https://www.aar.org/wp-content/uploads/2021/04/2021-04-07-railtraffic.pdf#page=1) | 55,425 % | +22,2 pts | exclue : date publique non vérifiée |
| 10 avril | [PDF daté dans le chemin](https://www.aar.org/wp-content/uploads/2021/04/2021-04-14-railtraffic.pdf#page=1) | 54,587 % | +13,8 pts | exclue : date publique non vérifiée |
| 17 avril | [communiqué du 21 avril](https://www.aar.org/news/rail-traffic-for-the-week-ending-april-17-2021/) | 55,439 % | +13,1 pts | 23 avril |
| 1er mai | [communiqué du 5 mai](https://www.aar.org/news/rail-traffic-for-april-and-the-week-ending-may-1-2021/) | 55,452 % | +4,4 pts | 7 mai |

Dans les deux éditions dont l'heure n'est connue qu'au jour, la part varie de **+0,013 point**, mais l'écart annuel baisse de **8,7 points**. L'[AAR du 21 avril](https://www.aar.org/news/rail-traffic-for-the-week-ending-april-17-2021/) avertit que les fermetures de 2020 gonflent certaines comparaisons. C'est un motif pour tester la part relative et, séparément, un dénominateur saisonnier à plusieurs millésimes, pas pour déclarer une causalité BTC.

Piste publique distincte : le [STB](https://www.stb.gov/reports-data/rail-service-data/) publie des données de vitesse et d'immobilisation avec des corrections. Le [texte initial](https://public-inspection.federalregister.gov/2016-29131.pdf#page=51) fixe une heure limite de transmission au régulateur, pas une heure publique. Vérifier archives d'origine et disponibilité séparément avant de les associer à l'AAR. Les [PDF AAR](https://www.aar.org/wp-content/uploads/2021/04/2021-04-07-railtraffic.pdf#page=1) portent une mention de droits : ici seulement liens, calculs et quelques agrégats dérivés, pas de redistribution ni autorisation de collecte intégrale déduite.

[Protocole](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/railrotation_d1.mjs). Rejouer `auditRail` sur les totaux nationaux des sources et le statut daté, calcul sans dépendance, deux exécutions identiques et fixture de total incohérent rejeté. Quatre cohérences, deux dates admises, aucun fit ni données BTC.
