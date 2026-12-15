# H1 : réapprendre les transitions récupère l’essentiel du gain de token exact

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont et sources gelées](../20261215_h1_preq_exact_earlier_replication/REPORT.md). Les métriques publiées sont extraites de `eval.union`. Même 17 520 h par cohorte (une observation de 2020–21 avec repli uniforme comme dans le test amont).

| Grammaire et cohorte | Figé | Biais seul | Biais + transitions | Biais + quatre traits | Complet |
|---|---:|---:|---:|---:|---:|
| Mouvement 2018–19 | 38,62 % | 40,76 % | 41,62 % | 40,59 % | 41,71 % |
| Récurrence 2018–19 | 38,57 % | 40,19 % | 41,61 % | 39,99 % | 41,56 % |
| Mouvement 2020–21 | 34,22 % | 35,03 % | 35,09 % | 35,03 % | 35,05 % |
| Récurrence 2020–21 | 34,05 % | 34,82 % | 35,04 % | 34,84 % | 34,86 % |

Pour Mouvement 2018–19, les transitions gagnent **+1,03 point** [0,35 ; 1,69] contre les quatre premiers traits, à budget d’actualisation égal. Récurrence donne +1,62 [0,90 ; 2,29]. Les écarts ne se reproduisent pas nettement en 2020–21 (+0,06 et +0,20 point, IC incluant zéro). Le modèle de transitions approche le top-1 complet mais ne le dépasse pas systématiquement sur la perte logarithmique : pour Mouvement 2018–19, 1,22746 contre 1,22330. L’adaptation partielle ne démontre pas à elle seule une équivalence avec l’adaptation complète.

La direction du modèle de transitions reste sous CUT : **55,27 contre 57,27 %** en 2018–19 et **53,37 contre 55,31 %** en 2020–21. Contrôle du gel des poids non sélectionnés exécuté. L’expérience suppose une disponibilité nominale à la clôture ; voir le [stress de réception](../20261215_h1_preq_token_receipt_stress/REPORT.md). Pas de confirmation directionnelle. Réserve 2022–2026 fermée.
