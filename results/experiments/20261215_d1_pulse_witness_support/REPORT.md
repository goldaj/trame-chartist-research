# J+1 · Compter seulement les rotations qui modifient la phase ne sauve pas le modèle

Le [contrôle synthétique](../20261215_gram_rhythm_phase_alias/REPORT.md) a montré qu'une rotation peut laisser un rythme inchangé. Sur les données BTC, celle de six heures modifie effectivement la phase sur **257/366** fenêtres en 2020 et **263/364** en 2021, mais seulement **21 et 20 décisions**. Celle d'une heure modifie 342 et 343 phases, mais 17 décisions chaque année. Aucun nouveau fit et aucun choix de rotation après résultat.

| Sous-ensemble où la rotation modifie vraiment la phase | Vraie phase | Témoin tourné | TWIN mêmes jours |
|---|---:|---:|---:|
| 1 h, 2020 | 52,45 % | 50,50 % | 56,46 % |
| 1 h, 2021 | 51,96 % | 51,69 % | 55,72 % |
| 6 h, 2020 | 52,06 % | 56,14 % | 57,40 % |
| 6 h, 2021 | 49,76 % | 49,79 % | 55,49 % |

Sur les désaccords de décision, la vraie phase gagne 12 fois contre 5 face à la rotation d'une heure en 2020, puis 9 contre 8 en 2021. Contre six heures, elle perd 5 contre 16 en 2020, puis fait 10–10. La comparaison entre deux rotations varie, mais **TWIN reste meilleur sur tous les supports**. L'alias du témoin ne suffit donc pas à expliquer le résultat négatif initial.

Rejeu identique des scores originaux, et aucune décision changée quand le token de phase ne change pas. Sous-ensembles descriptifs définis par les mots passés, non par les réponses, et non comparables aux références globales. Pas de réserve ni valeur unitaire. Rejeu du [pilote précédent](../20261215_d1_balanced_pulse_phase/REPORT.md) avec son script public comme dernier argument de [ce contrôle](check.py). [Protocole](PROTOCOL.md) · [Métriques](metrics.json).