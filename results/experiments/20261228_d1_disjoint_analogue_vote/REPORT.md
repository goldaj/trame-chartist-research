# J+1 — vote des suites d'analogues disjoints

[Protocole](PROTOCOL.md) épinglé à e9319417f2790309ca0df35f6b4d730da4c03664. Le signe après chacun des quatre mots historiques est connu à l'origine, sans recours à la cible t+1. Le signe après le bloc le plus récent est exactement le premier signe du mot actuel : FIRST est donc un témoin de contenu du mot actuel et non une prédiction indépendante. Tous les votes sont des catégories conditionnées par LAST, pas des recommandations de transaction. 1 048 576 états contrôlés contre implémentation chronologique indépendante ; complément commun inverse chaque vote. CLOSE diffère d'ALL sur 283 072 états, SIGNED de CLOSE sur 233 712, FAR de CLOSE sur 479 112. DISTANCES et réponses historiques sont disjointes au sens des blocs, pas au sens statistique : les origines se chevauchent.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 53.068 | 46.597 | 44.368 | 51.005 | 57.362 |
| FIRST | 44.059 | 48.480 | 50.224 | 53.676 | 47.349 | 51.864 |
| ALL | 47.452 | 49.936 | 48.161 | 49.338 | 53.176 | 54.271 |
| CLOSE | 46.422 | 48.269 | 45.902 | 49.776 | 51.005 | 54.259 |
| FAR | 48.164 | 54.991 | 51.270 | 49.808 | 53.116 | 49.882 |
| SIGNED | 44.059 | 49.954 | 49.958 | 47.097 | 47.046 | 57.362 |

BA en %. 36 ajustements (6 bras × 6 fenêtres) ; six LAST reproduits. 2020/21 : CLOSE 54.259 vs LAST 57.362, 63 réparations/100 dégradations ; borne -5.558 pp, vs ALL -2.148. SIGNED contient un vote distinct de CLOSE sur 174 jours, mais sa tête prend exactement les mêmes décisions que LAST. Le témoin FIRST gagne en 2018 (53.676, borne +3.559 vs LAST), perd en 2020/21. Aucun des deux choix de voisinage proche ne satisfait tous les critères ; les gains anciens ne sont ni transportés ni indépendants. Aucun 60 % confirmé, pas de promotion, réserve fermée. [Agrégats](metrics.json), [code JS](run.js) : CSV Bitstamp épinglé réduit aux lignes antérieures à 2022, FNV1a64 exigé. Aucun prix, poids ni résultat individuel publié.
