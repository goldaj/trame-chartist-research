# GRAM — Un cycle de votes peut n’être qu’un effet des données manquantes

Sur **13 824 combinaisons synthétiques** de trois observations et de leurs masques, la majorité par paires annonce un cycle dans **486 cas avec au moins une donnée masquée**. **426 sur 486 (87,65 %)** ne concordent pas avec le cycle signé de la suite complète. Ce taux dépend d'une énumération uniforme et ne décrit pas le marché.

| Séances où les trois canaux sont présents | Cas | Cycles par paires | Cycles absents ou d'autre signe dans le complet | Cycles sur support commun |
|---|---:|---:|---:|---:|
| 0 | 5 832 | 324 | 300 | 0 |
| 1 | 5 832 | 162 | 126 | 0 |
| 2 | 1 944 | 0 | 0 | 0 |
| 3 | 216 | 12 | 0 | 12 |

**Exemple** : ABC, ABC, BCA, en masquant A, C et B respectivement. Les votes observables donnent B>C à la première séance, A>B à la deuxième et C>A à la troisième : cycle exact selon le lecteur, alors que le mot complet reste transitif. Le support commun évite ce cas, mais abandonne aussi des cycles réels quand des valeurs manquent. Il ne faut donc pas remplacer « indéterminé » par « pas de cycle » ; publier séparément le support et les cas indéterminés.

Contrôle d’invariance : inverser ensemble les trois rangs et leurs masques ne change aucun résultat. Prochain comparatif marché : même fenêtre, compte par paire, compte commun et témoin horaire/âge. Pas de report de valeur, pas de signal BTC testé et aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](fixture.js), `node fixture.js`.
