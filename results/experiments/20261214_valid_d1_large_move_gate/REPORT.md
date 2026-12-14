# VALID · Prévoir l’amplitude aide peu à choisir une correction de direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

1 063 jours d’ajustement. Cible auxiliaire distincte : prochaine variation absolue d’au moins `log(1,01)` ; les caractéristiques s’arrêtent un jour avant l’origine. Aucun modèle de direction n’est réajusté.

| Test | Prévalence d’un grand jour | AUROC volatilité 7j | AUROC modèle | Grands jours parmi les retenus du modèle | Brier modèle / constante |
|---|---:|---:|---:|---:|---:|
| 2020 (366 jours) | 66,12 % | 0,583 | 0,595 | 25/31 (80,65 %) | 0,22001 / 0,22445 |
| 2021 (365 jours) | 75,07 % | 0,562 | 0,555 | 56/74 (75,68 %) | 0,19026 / 0,19187 |

Le seuil de sélection est le 75e centile TRAIN, pas un quartile réglé à nouveau en suivi. La couverture change de 31 à 74 jours. Parmi les désaccords du trio, ce filtre récupère une erreur réparable sur 28 en 2020 (une réparation et une dégradation possibles sur deux choix) et trois sur douze en 2021 (trois contre quatre). La volatilité 7j seule atteint cinq sur douze en 2021, mais six désaccords sélectionnés ne sont pas des erreurs de TWIN. Même le filtre fictif qui connaît l’amplitude finale ne capture pas plus de réparations que sa part des désaccords (60,71 % contre 61,40 %, puis 58,33 % contre 60,00 %). Cela limite **ce menu**, pas tout usage de la volatilité.

Conclusion : légère information sur la prochaine amplitude, insuffisante pour décider à l’avance quand corriger le **sens**. Ne pas adopter de seuil ou de routeur directionnel. Contrôle UTC passé ; pas d’accès à la réserve ni ordre. Rejouer le script avec les quatre gels TWIN et experts, puis le dossier des minutes Bitstamp.
