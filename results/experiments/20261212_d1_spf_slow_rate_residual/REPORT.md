# J+1 — L'enquête SPF n'améliore ni les taux de marché seuls ni TWIN

[Protocole](PROTOCOL.md) 742e08b. Précontrôle UTC, empreintes, seuil, préfixe et jointures vérifiés. **574 jours / sept éditions TRAIN**, 1 801 / 21 éditions en test apparié. Les origines du 6 décembre 2021 et après restent TWIN, même si d'anciens taux sont encore frais. Taux garde J+1 06 UTC, enquête au prochain minuit local, pas d'affirmation d'heure historique exacte.

| Bras apparié | BA | Brier |
|---|---:|---:|
| TWIN | 54,509 % | 0,247628 |
| Calendrier et âge | 52,832 % | 0,248396 |
| Nominal et compensation | 52,114 % | 0,248606 |
| Marché + CPI SPF | 51,878 % | 0,248690 |
| CPI de l'édition précédente | 52,051 % | 0,248658 |

Primaire : 182 corrections, 211 nouvelles erreurs ; **−2,63 points** à TWIN [−4,744 ; −0,527], **−0,235** à marché seul [−1,058 ; +0,582] et **−0,173** au retard [−0,743 ; +0,433], IC descriptifs 95 % par mois. Sur 1 826 jours avec repli : **51,947 % vs 54,521 %**. L'historique ancien ajoute des jours, mais seulement sept éditions exploitables pour apprendre l'effet incrémental. Ce test n'identifie aucun gain du niveau d'enquête et ne réfute pas d'autres interactions parcimonieuses préspécifiées. Aucun candidat.

Rejouer `PYTHONPATH=. python /chemin/check.py` depuis racine des archives BTC, caches Treasury frères, versions/empreintes et 28 communiqués dans le code. Pas de prix ni cas individuels, réserve fermée.
