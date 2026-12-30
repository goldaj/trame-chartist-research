# H+1 — les rangs de déplacement normalisé par le volume ne sont pas un gain robuste

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), préenregistrement `780ad22a8b374dfd32c9e20ca82ac44cd058835d`. 4/4 BA parent LAST/COUNT8 exactement reproduites ; 18 nouveaux scores, 22 au total. 16 SHA, 6 561 grilles, 364 préfixes, 4 215 TRAIN et 4 416 CAL, deux replays identiques 4,119/4,122 s (une CPU). SHA-256 JSON `f558c9384a1d7322d4d833e4ab2124b8de0e89c4f453c9a856ab55e351c7d6e4`. 1 335 cas par fenêtre. Pas de réserve ouverte.

| Période | LAST | COUNT8 | IMPACT | RANGE-IMPACT | BODY-IMPACT | VOLUME | RANGE | RETURN | IMPACT-LAG7 | IMPACT-OLDER | IMPACT-JOINT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019AugSep | 54,954 % | 55,268 % | 54,954 % | 54,954 % | 54,954 % | 54,954 % | 54,954 % | 54,954 % | 54,954 % | 54,954 % | 54,459 % |
| 2019NovDec | 57,019 % | 57,022 % | 57,019 % | 57,019 % | 57,019 % | 57,019 % | 57,019 % | 57,019 % | 57,019 % | 57,019 % | 57,605 % |

**Le rang seul ne change pas la décision.** Les huit états non joints donnent tous exactement LAST dans les deux fenêtres (16/18 bras). Les contrôles de volume et de déplacement ne produisent pas de choix différent. Pourtant, le rang RANGE-IMPACT diffère de IMPACT sur 592/577 cas ; BODY-IMPACT sur 296/284, retard7 sur 935/932. Ces différences sont entre alphabets de même cardinalité et n'impliquent pas un contenu prédictif. Chaque origine est supportée en TRAIN et CAL.

IMPACT-JOINT : 54,459 % puis 57,605 %, contre LAST 54,954 puis 57,019. Les 51 et 47 bascules sont exclusivement des réparations de classe 1 et dégradations de classe 0 : 21R/30D en août–septembre, 27R/20D en novembre–décembre. Bornes appariées −1,310/−0,263 pp contre LAST, −1,618/−0,271 contre COUNT8. La borne absolue récente est 55,371 %. Le plafond fixe libre et sous support TRAIN+CAL est 56,186 puis **58,090 %**, même avec les réponses connues ; pas une borne générale sur toute grammaire dynamique. La valeur de comparaison brute du champ codeDiffImpact n'est pas pertinente pour JOINT, alphabet de taille différente.

**0/18** bornes positives LAST, **0/18** positives COUNT8, **0/18** scores à 60 %. Le proxy volume×clôture n'est pas un volume réellement échangé en dollars ni une estimation causale d'impact. Aucun gain transporté et aucune promotion. Ne pas retuner les rangs. Les références CUT/TWIN gelées ne sont pas appariées à ces dates, donc aucune prétention de les dépasser.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_S1 BTC_2018_T3 BTC_2018_T4 BTC_2019_M08_09_11_12 > metrics.json`. Les fichiers autorisés sont identifiés par les SHA dans le code. Aucun prix, cas individuel ni poids publié.
