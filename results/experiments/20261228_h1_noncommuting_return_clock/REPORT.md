# Transfert H+1 du retour de permutation S3

[Protocole avant résultats](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 archives natives SHA256, 8 740 TRAIN, deux cohortes DEV de 1 444 h. 6 561 mots/52 488 préfixes ; 932/4088/6200 différences de frontière vs ABEL/RANK/FIX4, parité avec le JS J1. Replays exacts, SHA256 de la sortie triée `2cc88abc2355998867831320cb9bdfd2ab5ef3b80f49fb27fca78f991f61646e`. 16 évaluations. 1 854 mots S3, 954 avant cap (contrôle ABEL 2 162/1 706, RANK 1 958/1 122), donc pas d'alias d'horloge fixe.

| DEV | LAST | AGE | S3 | ABEL | RANK | FIX4 | CLOCK-LAG | TOKEN-LAG | Borne S3−LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55,058 | 55,058 | 54,372 | 55,325 | 54,235 | 55,058 | 54,680 | 54,862 | -1,633 |
| 2019NovDec | 56,932 | 56,932 | 56,190 | 57,066 | 55,366 | 56,932 | 57,235 | 56,996 | -1,501 |

**Conclusion : le transfert de la frontière fonctionne, pas celui de l'avantage directionnel.** Août–septembre S3 54,372 % vs LAST 55,058 %, 28 réparations/39 erreurs nouvelles, borne −1,633 pp ; novembre–décembre S3 56,190 % vs LAST 56,932 %, 31/42, borne −1,501 pp. S3 diffère de ABEL sur 1 042 et 1 206 codes, sans borne positive contre ABEL ni CLOCK-LAG. ABEL +4 et +2 bonnes réponses nettes contre LAST ; leurs bornes sont négatives. CLOCK-LAG +4 nettes au second segment (57,235 %, borne −0,234 pp), pas de preuve contre le témoin. AGE/FIX4 reproduisent LAST sur ces deux cohortes. Aucun gain robuste ni sélection sur les résultats. Les scores ne sont pas un appariement à CUT gelé, la réserve 2022–26 est intacte.

Rejouer `python run.py <archives 2018 S1> <2018 T3> <2018 T4> <2019 quatre mois>`. Agrégats uniquement.
