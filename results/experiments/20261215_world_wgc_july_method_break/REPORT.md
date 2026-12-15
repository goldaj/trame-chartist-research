# Flux ETF or : rupture de méthode au 1er juillet 2021

Le [rapport de juin du World Gold Council](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows/2021/june), daté du **23 juillet 2021**, indique en note 11 une modification effective au **1er juillet**, y compris pour les données historiques recalculées. Auparavant, la variation en tonnes prenait la différence entre les avoirs en dollars reconvertis en métal ; pour la plupart des fonds, la nouvelle mesure convertit plutôt en tonnes les flux estimés en dollars. Il ne faut donc pas reclasser toutes les anciennes valeurs d'un fichier actuel comme si elles avaient été publiées sous cette définition au même moment. La modification ne prouve pas l'origine du résidu d'avril dans [le contrôle précédent](../20261215_world_wgc_etf_vintage_gate/REPORT.md).

| Mois observé | Première date d'article vérifiée ici | Tonnage annoncé |
|---|---|---:|
| Mai | [7 juin 2021](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2021/06) | +61,3 t, 3 628 t détenues |
| Juin | [23 juillet 2021](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows/2021/june) | +2,9 t, 3 624 t détenues |
| Décembre | [7 janvier 2022](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows/2021/december) | Édition exclue de la recherche pré-2022 |

La publication de juin arrive **23 jours après la fin du mois** ; une jointure à J+7 l'anticiperait de **16 jours** dans ce cas. Le flux annoncé est positif, mais l’écart entre les stocks annoncés vaut −4 t, soit un résidu de −6,9 t en calculant variation de stock moins flux. Les dates, millésimes et champs doivent rester distincts ; avec seulement le jour d’article, utiliser un jalon conservateur au lendemain UTC et ne pas inventer l'heure de réception. Aucun téléchargement authentifié, import de graphique actuel, fit, score ou observation hors réserve dans un modèle. `node check.mjs` refait les deux calculs.
