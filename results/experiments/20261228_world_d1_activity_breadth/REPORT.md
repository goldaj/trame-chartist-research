# Largeur d'activité des pairs — J+1

[Protocole préalable](PROTOCOL.md), commit `bb3a7865e6ca6dbcea0534b55450e12393224cca`. 64 ajustements, Bitstamp quatre actifs USD, deux fenêtres communes. 384 vérifications synthétiques de permutation ; 24/64 configurations où tourner les volumes entre pairs change ALIGN. Même masse d'activité, association différente. Aucun résultat de marché indépendant.

| Cible | TEST | TRAIN / TEST | LAST | COUNT | ACT | OWN | ALIGN | LAG-ACT | LAG-ALIGN | ROT-ALIGN |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 362 / 365 | 51,005 % | 51,968 % | 52,087 % | 53,711 % | 53,300 % | 51,023 % | 51,605 % | 49,809 % |
| ETH | 2019–2019 | 362 / 365 | 56,510 % | 53,396 % | 54,864 % | 54,992 % | 54,521 % | 52,258 % | 49,642 % | 54,110 % |
| XRP | 2019–2019 | 362 / 365 | 58,100 % | 56,267 % | 58,265 % | 50,980 % | 54,630 % | 53,469 % | 53,650 % | 58,967 % |
| LTC | 2019–2019 | 362 / 365 | 53,709 % | 53,086 % | 48,529 % | 52,372 % | 48,521 % | 54,062 % | 53,303 % | 49,632 % |
| BTC | 2020–2021 | 727 / 731 | 57,362 % | 59,011 % | 54,040 % | 54,482 % | 54,135 % | 52,842 % | 54,019 % | 54,448 % |
| ETH | 2020–2021 | 727 / 731 | 55,271 % | 55,506 % | 57,232 % | 56,004 % | 55,077 % | 56,085 % | 55,049 % | 57,412 % |
| XRP | 2020–2021 | 727 / 731 | 56,684 % | 57,029 % | 55,721 % | 54,967 % | 57,192 % | 53,183 % | 53,898 % | 56,415 % |
| LTC | 2020–2021 | 727 / 731 | 53,245 % | 51,533 % | 53,413 % | 52,383 % | 50,773 % | 51,540 % | 51,660 % | 52,917 % |

**Pas de gain transporté.** BTC 2020/21 : ACT 54,040 %, ALIGN 54,135 % contre COUNT 59,011 %, bornes descriptives unilatérales des écarts −8,220 et −8,163 points. Ils modifient 282 et 311 choix contre COUNT ; la différence de représentation est donc réelle, pas un simple alias. ALIGN et ROT-ALIGN diffèrent sur 57/731 origines, mais le témoin roté a un score nominal supérieur. Aucun des bras nouveaux, sur les huit combinaisons cible/fenêtre, n'a de borne positive contre COUNT. Même ACT ETH 57,232 % (COUNT 55,506 %) a borne −0,543. Pas de sélection de cible a posteriori.

Les comparaisons portent sur des dates historiques communes, non sur la banque gelée TWIN. Volume total, pas de flux signé. Rotation/retard sont des contrôles descriptifs, pas expériences physiques. La composition des alphabets peut modifier la régularisation ; ne pas conclure que tout volume est inutile.

[Code](run.py) et [agrégats](metrics.json), deux sorties strictement identiques, SHA-256 `c0bcb0b2311e0ced9e5d2a3d49b52895c5cdd62e4aa72a8e4fb75d2242cd6e7b`. Une erreur de variable temporaire du bootstrap a été corrigée avant production des scores ; aucun hyperparamètre ni hypothèse changé. Exécution Python avec six chemins d'archives locales dans l'ordre BTC 2018/19, BTC 2020/21, ETH idem, XRP, LTC ; les SHA sont vérifiés dans le code. Aucun prix, poids ajusté, cas individuel ni réserve publiés. Aucun ordre. Pas de promotion.
