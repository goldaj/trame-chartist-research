# Excursion effacée : effet d’ordre face aux témoins, mais baisse face à TWIN
Sur **731 jours 2020–21**, le correcteur « première excursion puis retour à l'ouverture » fait **55,640 %** contre **56,317 % TWIN**, et **56,292 %** pour le simple rendement terminal. Il bat les témoins inversé (**54,365 %**) et sans retour (**51,626 %**) en score brut, pas le modèle de référence. Sur 285 jours d'émission : **32 corrections contre 37 nouvelles erreurs**. Le Brier est plus bas de **0,00023** dans l'ensemble, mais uniquement meilleur en 2020, et ce n'est pas le critère de direction.

| Année | TWIN | Réel | Inversé | Sans retour | Terminal | Δ réel−TWIN, IC95 % |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 56,652 | 56,027 | 54,394 | 50,602 | 56,566 | −0,625 [−4,045 ; +2,906] |
| 2021 | 55,698 | 55,122 | 54,012 | 52,421 | 55,698 | −0,575 [−3,656 ; +2,345] |

Le renversement préserve les valeurs mais change le masque (361 émissions). Cette différence avec un témoin faible ne permet pas d'isoler le contenu à activation identique ; pas de promotion. Un test ultérieur demanderait un témoin où dates d'activation, origines et état terminal restent les mêmes. Horloge UTC et cibles recoupées sur **1 826 jours**, **1 095 TRAIN**, deux relectures identiques, [précontrôle](preflight.json) passé. L’archive est close avant 2022 pour ce test ; empreintes dans le [protocole](PROTOCOL.md). [Code](run.py) · [Métriques](metrics.json).
