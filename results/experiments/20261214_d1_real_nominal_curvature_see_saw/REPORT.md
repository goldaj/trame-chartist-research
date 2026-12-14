# J+1 — Le désaccord des courbures réelle et nominale ne bat pas TWIN

**230 jours appariés en 2021**, 246 TRAIN en 2016, dont respectivement 55 et 68 dates d’opposition. Les courbes 5/10/30 ans sont jointes par édition commune avant le changement de méthode ; pas de mélange entre publications relevées à des dates différentes. La porte prudente J+1 ne prouve pas l'heure historique de parution.

| Bras | Précision équilibrée |
|---|---:|
| TWIN local | **57,673 %** |
| Signe BTC seul | 43,830 % |
| + courbure réelle | 46,502 % |
| + courbure nominale | 48,244 % |
| + proxy de compensation | 48,062 % |
| + opposition simultanée | **47,392 %** |
| + opposition retardée (témoin) | 50,424 % |

L’opposition améliore le témoin BTC seul, mais fait moins bien que la courbure nominale et le placebo retardé. Elle modifie 111 décisions vs BTC seul sur 55 activations directes : la tête réajustée modifie aussi des prévisions hors du masque. Face à TWIN : 56 réparations et 76 erreurs, écart −10,281 points, IC95 descriptif [−18,540 ; −2,948]. Aucun gain net ni promotion. Le proxy de compensation n’est pas une mesure indépendante d’anticipations.

SHA des archives et gel `20ca62b57798c1683ef462bd897d8a5527649655`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz REAL_2016.xml REAL_2021.xml NOM_2016.xml NOM_2021.xml`. UTC et cohorte vérifiés, aucune réserve ni prévision par date publiée.
