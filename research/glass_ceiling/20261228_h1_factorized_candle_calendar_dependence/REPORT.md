# Dépendance calendaire du transfert de grammaire H1

[Protocole avant fit](PROTOCOL.md), qualification synthétique corrigée avant fit : la période 12 h était un diviseur de 24 h et supprimait toute variance. 24/24 BA reproduites au seuil 10⁻¹², 24 empreintes, 98 688 vérifications de normalisation. Deux sorties identiques (SHA-256 `f080aa1d2b000788c18760ca9d1d4ade898fe327720e2dc74dd5fd36434ef860`). Un cœur, données Bitstamp déjà qualifiées, aucun prix ou décision individuelle publié. Reserve 2022–26 fermée.

## Résultat apparié

Chaque moyenne porte sur trois deltas BA distincts, mêmes 1 430 heures par fenêtre, pas trois échantillons indépendants. Bornes descriptives 5 % par blocs 24 h, 2 000 tirages.

| Fenêtre | Bras | Moyenne delta BA (pp) | Borne synchrone | Borne indépendante naïve | Écart-type sync/indép. (pp) |
|---|---|---:|---:|---:|---:|
| 2019AugSep | NB-CANDLE | -0,798 | -1,665 | -1,547 | 0,535 / 0,468 |
| 2019AugSep | NB-ALL | -0,513 | -1,531 | -1,477 | 0,623 / 0,569 |
| 2019NovDec | NB-CANDLE | 1,400 | 0,554 | 0,681 | 0,524 / 0,437 |
| 2019NovDec | NB-ALL | 1,474 | 0,574 | 0,626 | 0,550 / 0,516 |

En novembre–décembre NB-CANDLE, les trois paires ont simultanément 13, 15 et 15 réparations, contre 3,98, 3,98 et 4,15 attendues sous indépendance marginale (BTC/LTC, BTC/ETH, LTC/ETH). Les différences de justesse ont des corrélations positives de 0,086 à 0,142. Toutes les corrélations par paires des quatre diagnostics sont positives. Les intervalles synchrones sont plus dispersés que les intervalles ignorant le calendrier dans les quatre comparaisons. Le témoin synthétique trois copies reproduit exactement l'intervalle d'une copie quand les tirages sont synchrones ; écart-type 0,293 vs 0,163 avec les tirages indépendants.

Le gain moyen en novembre–décembre reste descriptivement positif même avec les blocs synchrones ; août–septembre reste négatif, et le constat n'apporte aucune validation indépendante. Il est donc possible d'observer un effet partagé sans transport temporel. Un futur essai doit découpler époque et actifs ; ne pas choisir une pondération à partir de ces dates. CUT n'est pas apparié, aucun candidat promu, aucun 60 % confirmé.

## Reproduction

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_H1 BTC_2018_T3 BTC_2018_T4 BTC_2019 LTC_2019 ETH_2019`

24 BA rejouées, 4 diagnostics de dépendance (pas quatre nouveaux fits ni nouvelles grammaires). [Métriques agrégées](metrics.json).
