# D1-319 MARGINCAL — logistique de décision moins bonne à J+1

[Protocole](../../../research/s3r_d1/PROTOCOL_319_MARGINCAL.md) · [Code](../../../research/token_grammar/margincal_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée | Décisions changées |
|---|---:|---:|
| TWIN | 54,521 % | 0 |
| Logistique, intercepte seul | 53,580 % | 32 |
| Ridge sur 12 champs | 51,944 % | 344 |
| Logistique pondérée sur la marge, 12 champs | 51,749 % | 410 |

Sur 1 826 origines, écart face à TWIN **−2,772 points** (IC95 mensuel [−5,000 ; −0,445]). Brier 0,248799 contre 0,247736. Le mécanisme change 22,45 % des décisions sans les améliorer ; la légère avance descriptive horaire ne se transfère pas au quotidien. Deux calculs CPU identiques, mêmes données pré-2022 et garde d'embargo. Aucune réserve ni réglage après résultat.
