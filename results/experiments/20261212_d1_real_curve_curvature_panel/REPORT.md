# D1 — La courbure réelle normalisée perd aussi à J+1

**712 jours** couvrant 488 éditions sur le même support que le premier pilote réel. TRAIN : 697 jours, 480 éditions. Les entrées reprennent l’horloge de disponibilité simulée du protocole et la même échéance BTC que TWIN.

| Bras sur mêmes 712 jours | BA | Réparées / dégradées | Gain face à TWIN, IC 95 % mensuel |
|---|---:|---:|---:|
| TWIN | 56,094 % | — | référence |
| Courbure relative 7/20 ans | **53,900 %** | 12 / 30 | [−3,837 ; −0,539] pp |
| Courbure brute | 51,672 % | 63 / 89 | [−7,966 ; −0,300] pp |
| Pentes 5→10 et 10→30 normalisées | 50,536 % | 81 / 104 | [−9,250 ; −1,841] pp |
| Âge/jour seuls | 52,538 % | 48 / 71 | [−6,685 ; −0,377] pp |
| Courbure retardée d’une édition | 55,575 % | 12 / 18 | [−2,139 ; +1,042] pp |
| Courbure avec extraction au-delà de 2,2/1 pb | 53,211 % | 14 / 36 | [−4,664 ; −1,096] pp |

Le primaire perd **2,19 points**. Après repli sur toute la référence, 53,630 % vs TWIN 54,521 %. Ni valeurs brutes ni filtrage des petits écarts de méthode ne battent le retard ou le benchmark. Écarter cette famille sur ce lot, sans chercher de meilleurs seuils après coup. Le résultat ne permet pas de trancher sur des données de taux réellement indépendantes, ni ne prouve la disponibilité historique des courbes du Trésor aux horaires simulés.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [pilote précédent](../20261212_real_yields_first_panel/pilot.py) renommé `pilot_input.py`, mêmes XML épinglés. [Protocole](PROTOCOL.md). Aucun accès réservé.
