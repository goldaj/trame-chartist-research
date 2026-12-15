# VALID · Six heures d'or frais ne suffisent pas à arbitrer le menu BTC

Tester un signal disponible seulement de 10 h à 15 h (New York) sur les séances GLD impose de garder CUT en dehors de cette fenêtre. **Même avec les réponses, le menu CUT + min15/min5/only_h1 plafonne à 56,59 % en 2021**. Le résultat ne mesure ni les prix de l'or ni le pouvoir de prédiction d'une grammaire sur GLD.

| Plafond avec réponses connues, sur toutes les origines BTC | 2020 | 2021 |
|---|---:|---:|
| CUT sans changement | 56,82 % | 53,81 % |
| Séance GLD (1 512 / 1 506 heures éligibles) | 60,24 % | 56,59 % |
| Mêmes dates, heures 02–07 | 59,91 % | 56,99 % |
| Mêmes dates, heures 18–23 | 60,20 % | 57,35 % |
| Menu libre 24 h/24 | 76,08 % | 72,55 % |

En 2020 la séance devrait capter **92,9 %** de sa masse de réparations sans dégrader aucune décision pour atteindre 60 %. Déclencher seulement 10 % des dégradations possibles rendrait même ce seuil inaccessible (104,4 % de la masse de réparations). En 2021 il en faudrait **222,8 %**, même sans nouvelle erreur. Une inversion rétrospective sans contrainte de menu dans la même fenêtre monte néanmoins à 64,48 % et 62,13 % : le plafond vient de **la combinaison** de cette fenêtre et du menu, pas du calendrier seul. L'inversion libre n'est pas un candidat.

Diagnostic sur 503 séances appariées pour les trois fenêtres ; deux dates de bord UTC/exercice exclues des fenêtres mais pas du score BTC global de référence. Conversion heure d'été testée. Fenêtre indicative à couverture optimiste, pas de garantie de données réelles disponibles ni de prise en compte des demi-séances. L'or comme contexte différé, d'autres sources 24/7, ou un autre menu peuvent élargir la couverture. Aucun fit ni réserve, aucun cours lu à partir de 2022 ou publié. Rejeu `python check.py <CUT> <CENSOR> <archive officielle GLD>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).