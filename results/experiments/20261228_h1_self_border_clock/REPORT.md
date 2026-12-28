# Auto-bords H+1 : des frontières nouvelles, quatre alias exacts de LAST

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [J+1](../20261228_d1_self_border_clock/REPORT.md)

Même mécanisme et dix bras sans réglage. Après réinitialisation aux lacunes, TRAIN 8 740 heures et deux fenêtres DEV de 1 444 heures. Tous les bras prédisent sur les mêmes origines.

| Bras | Août–sept. BA | Nov.–déc. BA | Borne basse vs LAST août–sept. (pp) | Borne basse nov.–déc. (pp) | 
|---|---:|---:|---:|---:|
| LAST | 55,058 | 56,932 | 0,000 | 0,000 |
| AGE | 55,058 | 56,932 | 0,000 | 0,000 |
| LENGTH | 55,058 | 56,932 | 0,000 | 0,000 |
| EMIT | 55,058 | 56,932 | 0,000 | 0,000 |
| BORDER | 54,807 | 56,707 | -0,753 | -0,538 |
| MIRROR | 54,627 | 56,433 | -0,960 | -1,138 |
| ANTI | 54,706 | 56,054 | -0,851 | -1,525 |
| FIX4 | 55,058 | 56,932 | 0,000 | 0,000 |
| CLOCK-LAG | 54,970 | 56,139 | -0,892 | -1,342 |
| TOKEN-LAG | 54,663 | 56,635 | -0,845 | -0,617 |

BORDER émet respectivement 239 et 245 mots, 179 et 191 fermetures actives, contre 243/238 MIRROR, 244/247 ANTI et 361/361 FIX4. CLOCK-LAG reprend les mêmes durées (1 970 frontières appariées sur tous les segments) mais contenu différent sur 935/946 origines. BORDER vs CLOCK-LAG : −4/+8 bonnes réponses nettes, bornes −1,033/−0,106 pp ; vs LAST −3/−3 nettes, bornes négatives. AGE, LENGTH, EMIT, FIX4 ont **exactement zéro décision différente de LAST sur les deux fenêtres**, même si la NLL peut varier : ce n'est pas encore un certificat sur tout l'alphabet. Pas de transfert du résultat local J1, ne pas retuner.

6 561 mots synthétiques, 32 805 exécutions, 262 440 contrôles de préfixe, 1 970 durées historiques exactes, 20 évaluations. Deux sorties identiques ; empreintes des 16 archives antérieures à 2022 vérifiées. Données et prédictions individuelles non publiées, aucune réserve. Témoins locaux non appariés à CUT.
