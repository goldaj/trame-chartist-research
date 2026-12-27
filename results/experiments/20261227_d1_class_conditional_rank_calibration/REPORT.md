# Calibration de rang conditionnelle à la classe J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/422a27d6b1477b7e1f546c68644808478306489d/results/experiments/20261227_d1_class_conditional_rank_calibration/PROTOCOL.md), 1087 TRAIN 2012–14, 731 CAL 2015–16, 1826 TEST 2017–21; 3 fits et 48 bras/rejeux, 5205 ms, fixtures PASS. RANK-ONLINE inclut seulement le vrai résultat des cas déjà notés. Aucun réentraînement du score.

| TEST | Grammaire | RAW % | RANK-FIX % | ONLINE % | PERM % | Borne gain rank vs RAW pp |
|---|---|---:|---:|---:|---:|---:|
| 2017–2017 | LAST | 53.403 | 53.403 | 53.403 | 53.403 | 0.000 |
| 2017–2017 | BAG | 47.288 | 45.354 | 45.354 | 45.354 | -4.248 |
| 2017–2017 | WORD | 50.806 | 50.806 | 50.806 | 50.806 | 0.000 |
| 2018–2018 | LAST | 44.368 | 44.368 | 44.368 | 44.368 | 0.000 |
| 2018–2018 | BAG | 48.692 | 49.165 | 49.165 | 49.165 | -3.055 |
| 2018–2018 | WORD | 45.813 | 45.813 | 45.813 | 45.813 | 0.000 |
| 2019–2019 | LAST | 48.995 | 48.995 | 48.995 | 48.995 | 0.000 |
| 2019–2019 | BAG | 53.794 | 51.172 | 51.172 | 51.172 | -6.200 |
| 2019–2019 | WORD | 55.624 | 55.624 | 55.624 | 55.624 | 0.000 |
| 2020–2021 | LAST | 42.638 | 42.638 | 42.638 | 42.638 | 0.000 |
| 2020–2021 | BAG | 50.398 | 49.983 | 49.983 | 49.983 | -2.656 |
| 2020–2021 | WORD | 51.715 | 51.715 | 51.715 | 51.715 | 0.000 |

## Observation et explication exacte

- Sur les 1826 cas TEST, **RANK-FIX, RANK-ONLINE et RANK-PERM prennent exactement les mêmes décisions dans chaque grammaire** (LAST/WORD reproduisent RAW ; BAG mêmes franchissements supplémentaires). Un second rejeu de vérification, instrumentation des comparaisons directes uniquement, confirme zéro divergence par vecteur et tous agrégats initiaux identiques. Ce constat ne découle pas de l'égalité des scores. 
- Les 135 changements BAG en 2020/21 (72 repairs,63 harms) donnent une baisse de BA car répartition des classes équilibrées ; 49,983 % vs RAW50,398, borne −2,656 pp. WORD51,715 inchangé, LAST42,638 faible (orientation fixée avant2015). Les gains relatifs contre LAST ne promettent pas une prévision supérieure sur cet horizon.
- Si L0(s)=#{score de classe0 < s}, C1(s)=#{score classe1 ≤ s}, alors p0=1−L0/(n0+1), p1=(1+C1)/(n1+1) ; p1−p0=(1+C1)/(n1+1)+L0/(n0+1)−1. Somme monotone : la règle est un **seuil de position près de la médiane de la mixture de classes rééquilibrées**, pas un apprentissage d'une nouvelle orientation ou d'un nouveau classement. Le contrôle monotone PASS. Ties et pseudocomptes font la différence à des scores discrets.
- Le retour d'expérience en ligne n'arrive pas à franchir un nouveau seuil sur ces cas. La calibration de rang n'ajoute pas d'information directionnelle. Ni garantie conformelle (non-échangeabilité), ni extension de la stratégie de seuil sur ce TEST. Aucune promotion, aucun score indépendant ni TWIN apparié, réserve fermée.
