# Multi-actifs · Les contacts médians relatifs évitent des dégâts sans battre le dernier signe

[Protocole](PROTOCOL.md) et [code](check.py) gelés avant fit, commit `d7b6c09233110f12f52a11d57cf914c9cdf56804`. 16 archives SHA-256, 64 évaluations/rejeux (16/16 parents exacts, 48 autres dont 24 témoins), 945 géométries, 6 561 mots synthétiques, 3 417/3 255/3 255 codes relatifs différents entre médianes/clôtures, 188 préfixes ; deux exécutions identiques 2,438/2,358 s, SHA-256 `2ee1d1d89f7431060701abc6087ce5662fa0bd120e4318dcdee7fe37a2cbb210`.

| Actif/période | LAST | COUNT | MID-BODY | CLOSE-BODY | MID-RANGE | CLOSE-RANGE | MID-WICK | CLOSE-WICK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 51,005 | 52,799 | 52,401 | 50,224 | 48,033 | 51,005 |
| BTC 2020–2021 | 57,362 | 57,365 | 57,362 | 53,936 | 53,954 | 55,664 | 54,984 | 57,362 |
| ETH 2019 | 56,510 | 52,652 | 52,817 | 57,804 | 52,806 | 57,244 | 57,304 | 55,051 |
| ETH 2020–2021 | 55,271 | 57,356 | 53,474 | 53,473 | 51,914 | 53,103 | 52,328 | 49,965 |
| XRP 2019 | 58,100 | 56,267 | 58,100 | 52,466 | 56,109 | 49,487 | 58,100 | 55,204 |
| XRP 2020–2021 | 56,684 | 55,998 | 56,684 | 53,413 | 55,236 | 49,249 | 56,684 | 50,162 |
| LTC 2019 | 53,709 | 54,557 | 53,709 | 54,414 | 51,802 | 54,707 | 51,329 | 53,709 |
| LTC 2020–2021 | 53,245 | 51,372 | 53,245 | 52,309 | 51,710 | 52,979 | 51,881 | 53,245 |

BTC récent : MID-BODY **57,362 %** contre CLOSE-BODY53,936 %, borne +0,618 pp, mais le premier est un alias exact LAST (532/731 soutien vs596 pour témoin). Les 389 codes différents et125R95D vs niveau témoin évitent sa dégradation ; aucune réparation propre vs LAST. MID-WICK fait54,984 %,48R56D (R hausse, D non-hausse), contre LAST57,362 %. CLOSE-WICK alias LAST récent ; son oracle TRAIN-support 60,595 % en2019 est rétrospectif, BA51,005 % réelle puis plafond57,362 % récent. Pas de détectabilité.

Le bénéfice relatif au témoin se répète sur XRP : MID-BODY gagne en 2019 et2020–21 mais est exactement LAST deux fois (58,100/56,684), alors que CLOSE-BODY tombe à52,466/53,413. MID-RANGE dépasse le témoin clôtures deux fois mais reste sous LAST (56,109/55,236). MID-WICK récent alias LAST, meilleur que CLOSE-WICK50,162. Au total six des24 bras réels ont une borne positive contre leur témoin, **quatre sont des alias LAST**. 0/48 borne positive LAST,2/48 COUNT,0 conjoint ;12 aliases LAST,0 BA≥60, un plafond supporté≥60 non causal et non répliqué. Le plus haut score réel 58,100 % XRP2019 alias LAST. Ne pas traiter des comparateurs faibles comme une victoire du signal. Aucun gain transporté, aucune promotion, réserve fermée. [Agrégats](metrics.json), sans sortie par cas.
