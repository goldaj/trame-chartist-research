# VALID — Les analogues apportent forcément des corrections distinctes du volume en 2020, pas en 2021

Mêmes origines et même CUT. On borne le recouvrement des corrections à partir des agrégats, sans prétendre avoir apparié les prédictions heure par heure.

| Lot | Heures réparées par le volume | Heures réparées par les analogues | Recouvrement possible | BA de l’oracle CUT + deux experts |
|---|---:|---:|---:|---:|
| 2020 | 287 | 357 | 0 à 287 | 60,783–64,369 % |
| 2021 | 698 | 620 | 0 à 620 | 61,688–69,065 % |

En 2020, les analogues apportent au moins **70 corrections autrement absentes du bras volume** ; l’incrément pondéré de plafond est au moins **0,775 point**. En 2021, les agrégats restent compatibles avec un recouvrement total des 620 réparations par le bras volume : la borne supérieure de 69,07 % n’est pas un résultat observé. La suite utile consiste à mesurer le recouvrement exact sur les prédictions gelées et, seulement s’il reste un gain matériel, à chercher quelles informations disponibles à l’origine permettent de choisir. Ces bornes supposent que l’oracle connaît les vraies réponses ; elles ne démontrent ni 60 % causal, ni indépendance des signaux. Réserve fermée.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
