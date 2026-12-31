# Isoler l'effet d'apprentissage après chaque token sur quatre marchés

**Résultat important pour le protocole : 0/32 mises à jour en ligne améliorent avec une borne positive le modèle gelé initialisé sur exactement les mêmes 332 observations.** 7/32 gains ponctuels, 8/32 alias exacts, maximum gain ponctuel +1,380 pp (XRP MIGRATION 2019, 56,998 % contre 55,618 %, borne −0,137 pp). À l'inverse, étendre une fois le modèle de 148 à 332 observations avant 2019 donne 4/32 bornes positives : ETH ORIGIN-RANK récent, XRP ORIGIN-RANK 2019 et récent, XRP COUNT récent. L'effet d'une information initiale supplémentaire ne doit donc pas être confondu avec l'effet de l'apprentissage pendant le test. Aucune borne conjointe positive contre LAST et COUNT, qu'ils soient statiques initiaux ou de même politique. Aucun score ≥60 %.

- BTC 2020/21 COUNT : initial 57,365 %, étendu 59,011 %, online 58,637 %. Les deux derniers scores retrouvent le témoin déjà observé [28 décembre](../20261228_world_d1_prequential_count_repair/REPORT.md), ce n'est pas une réplication indépendante. Écart online/étendu −0,374 pp, 3R/5D, borne −1,170 pp. Le score étendu a une borne absolue 55,851 %, et une borne −0,231 pp contre son initial. L'amélioration apparente par rapport au petit TRAIN vient ici de l'extension d'avant 2019, pas des mises à jour successives. LAST reste 57,362 % chez les trois politiques, exactement les mêmes décisions.
- BTC ORIGIN-RANK : 56,106 % initial et étendu (mêmes décisions), 55,808 % en ligne, 59R/52D vs étendu mais BA −0,298 pp (répartition des classes), borne −2,675 pp. MIGRATION :56,078/56,050/55,965 %, 61R/73D vs étendu, borne −2,415 pp. Aucun avantage confirmé de l'apprentissage en ligne face à la version statique étendue.
- Les mises à jour restent une procédure causalement correcte, non une garantie de signal. Pour les prochains tests, toujours établir le gel au même état initial, puis donner la différence online vs ce gel sur une période appariée, avec des témoins simples eux aussi mis à jour. Ne pas modifier le seuil sur ces dates.

[Protocole](PROTOCOL.md) gelé au commit 772cf97cb549a2ca67b8c7620fdc4dc3402cb57c, [code](run.py), [agrégats exhaustifs](summary.json). 32/32 BA témoins parent exactement reproduites ; 64 évaluations pour les politiques étendues/online, dont certains témoins COUNT déjà observés antérieurement ; 96 évaluations/rejeux au total, 0 nouvel alphabet.

| Actif/fenêtre | Bras | BA % | Borne vs initial pp | Borne vs étendu pp | R/D vs étendu | Borne LAST même politique | Borne COUNT même politique |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | LAST-FIXED | 51,005 | 0,000 | 0,000 | 0/0 | 0,000 | -3,619 |
| BTC 2019 | COUNT-FIXED | 51,651 | 0,000 | -2,734 | 13/15 | -2,309 | 0,000 |
| BTC 2019 | ORIGIN-RANK-FIXED | 50,222 | 0,000 | 0,000 | 0/0 | -2,938 | -4,769 |
| BTC 2019 | MIGRATION-FIXED | 50,787 | 0,000 | -3,678 | 41/46 | -2,436 | -3,621 |
| BTC 2019 | LAST-EXTENDED | 51,005 | 0,000 | 0,000 | 0/0 | 0,000 | -2,985 |
| BTC 2019 | COUNT-EXTENDED | 51,968 | -2,662 | 0,000 | 0/0 | -0,806 | 0,000 |
| BTC 2019 | ORIGIN-RANK-EXTENDED | 50,222 | 0,000 | 0,000 | 0/0 | -2,938 | -4,992 |
| BTC 2019 | MIGRATION-EXTENDED | 51,439 | -2,428 | 0,000 | 0/0 | -2,682 | -3,859 |
| BTC 2019 | LAST-ONLINE | 51,005 | 0,000 | 0,000 | 0/0 | 0,000 | -2,034 |
| BTC 2019 | COUNT-ONLINE | 50,855 | -3,777 | -1,903 | 0/4 | -2,228 | 0,000 |
| BTC 2019 | ORIGIN-RANK-ONLINE | 49,940 | -2,458 | -2,458 | 19/20 | -4,207 | -5,112 |
| BTC 2019 | MIGRATION-ONLINE | 50,042 | -3,056 | -3,791 | 18/24 | -4,161 | -4,119 |
| BTC 2020–21 | LAST-FIXED | 57,362 | 0,000 | 0,000 | 0/0 | 0,000 | -2,303 |
| BTC 2020–21 | COUNT-FIXED | 57,365 | 0,000 | -3,276 | 20/37 | -1,952 | 0,000 |
| BTC 2020–21 | ORIGIN-RANK-FIXED | 56,106 | 0,000 | 0,000 | 0/0 | -3,155 | -3,718 |
| BTC 2020–21 | MIGRATION-FIXED | 56,078 | 0,000 | -2,937 | 119/142 | -3,488 | -3,940 |
| BTC 2020–21 | LAST-EXTENDED | 57,362 | 0,000 | 0,000 | 0/0 | 0,000 | -2,749 |
| BTC 2020–21 | COUNT-EXTENDED | 59,011 | -0,231 | 0,000 | 0/0 | 0,609 | 0,000 |
| BTC 2020–21 | ORIGIN-RANK-EXTENDED | 56,106 | 0,000 | 0,000 | 0/0 | -3,155 | -4,756 |
| BTC 2020–21 | MIGRATION-EXTENDED | 56,050 | -2,871 | 0,000 | 0/0 | -4,179 | -5,929 |
| BTC 2020–21 | LAST-ONLINE | 57,362 | 0,000 | 0,000 | 0/0 | 0,000 | -2,522 |
| BTC 2020–21 | COUNT-ONLINE | 58,637 | -0,467 | -1,170 | 3/5 | 0,076 | 0,000 |
| BTC 2020–21 | ORIGIN-RANK-ONLINE | 55,808 | -2,675 | -2,675 | 59/52 | -3,278 | -4,618 |
| BTC 2020–21 | MIGRATION-ONLINE | 55,965 | -2,592 | -2,415 | 61/73 | -3,122 | -4,693 |
| ETH 2019 | LAST-FIXED | 56,510 | 0,000 | 0,000 | 0/0 | 0,000 | 0,528 |
| ETH 2019 | COUNT-FIXED | 52,652 | 0,000 | -2,138 | 9/11 | -7,129 | 0,000 |
| ETH 2019 | ORIGIN-RANK-FIXED | 55,219 | 0,000 | -4,347 | 37/39 | -4,347 | -0,933 |
| ETH 2019 | MIGRATION-FIXED | 53,356 | 0,000 | -4,945 | 66/66 | -6,404 | -3,424 |
| ETH 2019 | LAST-EXTENDED | 56,510 | 0,000 | 0,000 | 0/0 | 0,000 | -0,481 |
| ETH 2019 | COUNT-EXTENDED | 53,396 | -0,735 | 0,000 | 0/0 | -6,621 | 0,000 |
| ETH 2019 | ORIGIN-RANK-EXTENDED | 56,510 | -1,793 | 0,000 | 0/0 | 0,000 | -0,481 |
| ETH 2019 | MIGRATION-EXTENDED | 54,158 | -3,751 | 0,000 | 0/0 | -6,389 | -4,301 |
| ETH 2019 | LAST-ONLINE | 56,510 | 0,000 | 0,000 | 0/0 | 0,000 | 0,212 |
| ETH 2019 | COUNT-ONLINE | 53,914 | -0,873 | -1,434 | 20/19 | -4,881 | 0,000 |
| ETH 2019 | ORIGIN-RANK-ONLINE | 57,235 | -0,882 | -0,884 | 11/9 | -0,884 | 0,604 |
| ETH 2019 | MIGRATION-ONLINE | 55,109 | -1,771 | -1,998 | 24/19 | -3,270 | -2,193 |
| ETH 2020–21 | LAST-FIXED | 55,271 | 0,000 | 0,000 | 0/0 | 0,000 | -4,131 |
| ETH 2020–21 | COUNT-FIXED | 57,356 | 0,000 | -1,259 | 14/19 | -0,102 | 0,000 |
| ETH 2020–21 | ORIGIN-RANK-FIXED | 53,473 | 0,000 | -3,549 | 34/56 | -3,549 | -6,297 |
| ETH 2020–21 | MIGRATION-FIXED | 54,772 | 0,000 | -2,748 | 128/143 | -3,079 | -5,624 |
| ETH 2020–21 | LAST-EXTENDED | 55,271 | 0,000 | 0,000 | 0/0 | 0,000 | -4,572 |
| ETH 2020–21 | COUNT-EXTENDED | 57,591 | -0,782 | 0,000 | 0/0 | -0,205 | 0,000 |
| ETH 2020–21 | ORIGIN-RANK-EXTENDED | 55,271 | 0,076 | 0,000 | 0/0 | 0,000 | -4,572 |
| ETH 2020–21 | MIGRATION-EXTENDED | 53,934 | -4,411 | 0,000 | 0/0 | -4,446 | -7,065 |
| ETH 2020–21 | LAST-ONLINE | 55,271 | 0,000 | 0,000 | 0/0 | 0,000 | -3,735 |
| ETH 2020–21 | COUNT-ONLINE | 57,316 | -2,268 | -2,168 | 48/44 | 0,228 | 0,000 |
| ETH 2020–21 | ORIGIN-RANK-ONLINE | 55,119 | -0,556 | -1,676 | 19/18 | -1,676 | -4,358 |
| ETH 2020–21 | MIGRATION-ONLINE | 54,870 | -2,258 | -1,155 | 75/83 | -1,799 | -4,466 |
| XRP 2019 | LAST-FIXED | 58,100 | 0,000 | 0,000 | 0/0 | 0,000 | -1,278 |
| XRP 2019 | COUNT-FIXED | 56,267 | 0,000 | -3,209 | 19/18 | -4,955 | 0,000 |
| XRP 2019 | ORIGIN-RANK-FIXED | 52,421 | 0,000 | -6,193 | 32/51 | -8,947 | -8,603 |
| XRP 2019 | MIGRATION-FIXED | 54,932 | 0,000 | -3,837 | 65/59 | -6,667 | -5,472 |
| XRP 2019 | LAST-EXTENDED | 58,100 | 0,000 | 0,000 | 0/0 | 0,000 | -1,154 |
| XRP 2019 | COUNT-EXTENDED | 56,689 | -2,021 | 0,000 | 0/0 | -4,023 | 0,000 |
| XRP 2019 | ORIGIN-RANK-EXTENDED | 56,086 | 1,303 | 0,000 | 0/0 | -4,839 | -3,944 |
| XRP 2019 | MIGRATION-EXTENDED | 55,618 | -3,091 | 0,000 | 0/0 | -4,144 | -3,944 |
| XRP 2019 | LAST-ONLINE | 58,100 | 0,000 | 0,000 | 0/0 | 0,000 | -2,400 |
| XRP 2019 | COUNT-ONLINE | 56,501 | -2,112 | -3,632 | 15/15 | -5,538 | 0,000 |
| XRP 2019 | ORIGIN-RANK-ONLINE | 54,615 | -0,975 | -4,047 | 19/24 | -5,505 | -6,779 |
| XRP 2019 | MIGRATION-ONLINE | 56,998 | -1,466 | -0,137 | 18/11 | -2,029 | -3,570 |
| XRP 2020–21 | LAST-FIXED | 56,684 | 0,000 | 0,000 | 0/0 | 0,000 | -1,261 |
| XRP 2020–21 | COUNT-FIXED | 55,998 | 0,000 | -2,977 | 23/39 | -2,941 | 0,000 |
| XRP 2020–21 | ORIGIN-RANK-FIXED | 54,145 | 0,000 | -4,554 | 63/74 | -5,482 | -4,440 |
| XRP 2020–21 | MIGRATION-FIXED | 53,770 | 0,000 | -4,549 | 128/158 | -5,739 | -4,855 |
| XRP 2020–21 | LAST-EXTENDED | 56,684 | 0,000 | 0,000 | 0/0 | 0,000 | -2,572 |
| XRP 2020–21 | COUNT-EXTENDED | 57,716 | 0,514 | 0,000 | 0/0 | -0,876 | 0,000 |
| XRP 2020–21 | ORIGIN-RANK-EXTENDED | 56,709 | 0,447 | 0,000 | 0/0 | -1,966 | -3,222 |
| XRP 2020–21 | MIGRATION-EXTENDED | 55,686 | -0,680 | 0,000 | 0/0 | -3,234 | -4,459 |
| XRP 2020–21 | LAST-ONLINE | 56,684 | 0,000 | 0,000 | 0/0 | 0,000 | -1,841 |
| XRP 2020–21 | COUNT-ONLINE | 56,502 | -1,419 | -2,705 | 29/36 | -2,359 | 0,000 |
| XRP 2020–21 | ORIGIN-RANK-ONLINE | 56,502 | -0,436 | -1,969 | 45/51 | -1,273 | -2,214 |
| XRP 2020–21 | MIGRATION-ONLINE | 56,539 | 0,187 | -1,531 | 47/46 | -0,435 | -1,974 |
| LTC 2019 | LAST-FIXED | 53,709 | 0,000 | 0,000 | 0/0 | 0,000 | -3,429 |
| LTC 2019 | COUNT-FIXED | 54,557 | 0,000 | -1,302 | 7/6 | -1,953 | 0,000 |
| LTC 2019 | ORIGIN-RANK-FIXED | 53,348 | 0,000 | 0,000 | 0/0 | -3,194 | -4,049 |
| LTC 2019 | MIGRATION-FIXED | 53,709 | 0,000 | 0,000 | 0/0 | 0,000 | -3,429 |
| LTC 2019 | LAST-EXTENDED | 53,709 | 0,000 | 0,000 | 0/0 | 0,000 | -3,799 |
| LTC 2019 | COUNT-EXTENDED | 54,332 | -1,778 | 0,000 | 0/0 | -3,001 | 0,000 |
| LTC 2019 | ORIGIN-RANK-EXTENDED | 53,348 | 0,000 | 0,000 | 0/0 | -3,194 | -4,653 |
| LTC 2019 | MIGRATION-EXTENDED | 53,709 | 0,000 | 0,000 | 0/0 | 0,000 | -3,799 |
| LTC 2019 | LAST-ONLINE | 53,709 | 0,000 | 0,000 | 0/0 | 0,000 | -1,264 |
| LTC 2019 | COUNT-ONLINE | 52,177 | -4,446 | -3,631 | 1/9 | -4,572 | 0,000 |
| LTC 2019 | ORIGIN-RANK-ONLINE | 51,974 | -3,434 | -3,434 | 8/13 | -5,422 | -4,170 |
| LTC 2019 | MIGRATION-ONLINE | 51,569 | -5,456 | -5,456 | 39/47 | -5,456 | -5,275 |
| LTC 2020–21 | LAST-FIXED | 53,245 | 0,000 | 0,000 | 0/0 | 0,000 | -0,458 |
| LTC 2020–21 | COUNT-FIXED | 51,372 | 0,000 | -1,376 | 3/8 | -4,162 | 0,000 |
| LTC 2020–21 | ORIGIN-RANK-FIXED | 51,995 | 0,000 | 0,000 | 0/0 | -3,925 | -2,927 |
| LTC 2020–21 | MIGRATION-FIXED | 53,245 | 0,000 | 0,000 | 0/0 | 0,000 | -0,458 |
| LTC 2020–21 | LAST-EXTENDED | 53,245 | 0,000 | 0,000 | 0/0 | 0,000 | -1,094 |
| LTC 2020–21 | COUNT-EXTENDED | 51,973 | -0,069 | 0,000 | 0/0 | -3,533 | 0,000 |
| LTC 2020–21 | ORIGIN-RANK-EXTENDED | 51,995 | 0,000 | 0,000 | 0/0 | -3,925 | -3,668 |
| LTC 2020–21 | MIGRATION-EXTENDED | 53,245 | 0,000 | 0,000 | 0/0 | 0,000 | -1,094 |
| LTC 2020–21 | LAST-ONLINE | 53,245 | 0,000 | 0,000 | 0/0 | 0,000 | -1,079 |
| LTC 2020–21 | COUNT-ONLINE | 52,418 | -0,853 | -1,216 | 37/30 | -2,818 | 0,000 |
| LTC 2020–21 | ORIGIN-RANK-ONLINE | 51,227 | -1,526 | -1,526 | 9/16 | -4,576 | -4,509 |
| LTC 2020–21 | MIGRATION-ONLINE | 52,157 | -3,327 | -3,327 | 71/80 | -3,327 | -3,355 |

## Contrôles
16 SHA256 fichiers natifs vérifiés, 175 géométries, 6561 mots du parent, 188 contrôles de préfixe, 4 contrôles d'égalité de première décision online/gel étendu, 4 labels initiaux modifiés pour vérifier absence de fuite et 4 préfixes à 37 dates. Un seul thread CPU, Python 3.12.16/NumPy2.3.5, 2 reprises 2,961 et 2,815 s byte-identiques par cmp, SHA256 bc53dd032f695a1d593c5ff938635d0f30584171e1c7acbf8810eed8aee401f0 sur JSON indenté. Fichier publié compact, valeurs identiques. `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`. Aucune réserve 2022–26, aucune série ou prévision individuelle publiée. TWIN gelé descriptif seulement, non apparié.
