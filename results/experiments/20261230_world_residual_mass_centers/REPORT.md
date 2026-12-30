# WORLD J1 — barycentres temporels des masses résiduelles

**Décision : No-Go.** 72 nouveaux scores exploratoires (9 représentations × 4 actifs × 2 fenêtres), 24 replays de références, 96 évaluations totales. Aucun bras nouveau à borne positive contre LAST ni à BA ≥60 %. Les 32 alias exacts de LAST ne représentent pas des améliorations.

[Protocole fixé avant exécution](PROTOCOL.md), commit `3b1ea9c8015f28eb4639a51aa9dd05fe7af7f55d`. [Code](experiment.py), [résultats agrégés](results.json) ; Python 3.12.16, NumPy 2.3.5, un thread, 16 SHA de sources vérifiés, 148 origines TRAIN, 6 561 mots synthétiques, 188 préfixes. Deux exécutions identiques, 3,072 s et 2,937 s ; SHA-256 résultats `ab8de9dd313b7ac13686a8abb7f2aa97eb641fdcf9643ecd610bbf4748f68acc`, code `3b4885f8a37a98583270e29c4bd905b4a485d8f599009a689eb19faa7bc34bfd`. Parité exacte 24/24 BA avec [excursions résiduelles](../20261230_world_residual_contiguous_excursions/REPORT.md). D1 uniquement, prix Bitstamp déjà présents, aucune donnée ultérieure à 2021 ni commande de marché. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python experiment.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP2018-21> <LTC2018-21>` ; répertoires annuels JSON conformes aux empreintes intégrées. Les seuls horodatages hors année sont rejetés avant calcul.

## Résultats BA (%)

| Actif | Période | n | LAST | COUNT | RES-Q | NAT-CENTER | NAT-GAP | RES-CENTER | RES-GAP | RES-JOINT | RES-COUNT-CENTER | FACTOR-CENTER | RES-REV | RES-LAG7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 365 | 51,005 | 51,651 | 51,005 | 51,005 | 51,157 | 51,005 | 51,005 | 51,169 | 51,005 | 51,005 | 51,005 | 51,005 |
| BTC | 2020–21 | 731 | 57,362 | 57,365 | 57,362 | 57,362 | 56,246 | 57,362 | 57,362 | 57,206 | 57,362 | 57,362 | 57,362 | 57,362 |
| ETH | 2019 | 365 | 56,510 | 52,652 | 53,818 | 46,821 | 50,134 | 51,898 | 56,922 | 56,766 | 56,510 | 56,510 | 51,898 | 56,510 |
| ETH | 2020–21 | 731 | 55,271 | 57,356 | 52,546 | 50,836 | 48,015 | 50,928 | 49,758 | 54,330 | 55,271 | 55,271 | 50,928 | 55,271 |
| XRP | 2019 | 365 | 58,100 | 56,267 | 50,558 | 58,100 | 58,100 | 53,039 | 56,048 | 56,652 | 50,905 | 58,937 | 53,039 | 55,965 |
| XRP | 2020–21 | 731 | 56,684 | 55,998 | 49,312 | 56,684 | 56,684 | 52,310 | 56,075 | 56,094 | 52,159 | 55,634 | 52,310 | 53,491 |
| LTC | 2019 | 365 | 53,709 | 54,557 | 53,498 | 53,709 | 53,709 | 53,011 | 46,599 | 49,610 | 50,578 | 53,709 | 53,011 | 53,709 |
| LTC | 2020–21 | 731 | 53,245 | 51,372 | 52,735 | 53,245 | 53,245 | 51,874 | 48,904 | 50,979 | 53,274 | 53,245 | 51,874 | 53,245 |

COUNT ici = signe du dernier retour associé au nombre d'autres actifs positifs, pas COUNT8 natif. LAST est ajusté sur TRAIN et non le signe brut. Borne b = quantile inférieur unilatéral 5 % du bootstrap circulaire apparié, en points de pourcentage.

- BTC 2020–21 : RES-CENTER 373 codes distincts de NAT-CENTER et support 726/731, mais exactement LAST (57,362 %) et NAT-CENTER. Son plafond rétrospectif libre 57,589 %, avec support 57,362 %. Le nouveau code ne se traduit pas en nouvelle décision.
- RES-JOINT : 57,206 %, 542 dates soutenues, 50 réparations de classe 0 contre 61 dommages de classe 1 dans la comparaison LAST ; b −2,016 pp vs LAST, −1,880 vs COUNT. Plafond libre 58,719 %, soutenu 57,956 %. NAT-GAP 56,246 % (70 R classe 1, 66 D classe 0, b −3,470 LAST). La quantité totale de réparations ne suffit donc pas : BA dépend des classes.
- Le meilleur score nouveau est FACTOR-CENTER sur XRP 2019, 58,937 % contre 58,100 % LAST, 48 R classe 0, 39 D classe 1, b −2,877 pp. Sur XRP 2020–21, il descend à 55,634 % contre LAST 56,684 %. Le plafond maximal libre et soutenu de tous les nouveaux bras est NAT-GAP XRP 2019, 59,495 %, dont la décision effective reste LAST.
- RES-REV est le renommage exact du code ordre des centres (0↔2, 1 et 3 invariants) ; 8/8 fenêtres sans aucune décision différente de RES-CENTER, conformément au protocole. Ce témoin ne fournit pas un test indépendant du sens du temps pour cette table.
- 5/72 bornes positives contre COUNT, exclusivement ETH 2019, dont 3 alias LAST ; les deux non-alias demeurent négatifs contre LAST : RES-GAP et RES-JOINT. 0/72 contre LAST, 0/72 ≥60 %. Pas de promotion ni de recherche de seuil a posteriori.

## Conclusion

Le retrait du facteur médian change beaucoup les codes mais ne libère ni une capacité suffisante pour 60 %, ni une règle causale robuste. Abandonner cette famille pour ce panel et ce budget plutôt que multiplier les découpages. Les témoins anciens CUT/TWIN sur d'autres cohortes ne constituent pas une comparaison appariée ici. Pas de conclusion de rentabilité. Réserve fermée ; validation confirmatoire non effectuée.
