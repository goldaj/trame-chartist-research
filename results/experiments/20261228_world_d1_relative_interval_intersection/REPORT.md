# Intersection des enveloppes normalisées — monde J+1

Protocole gelé 81135373a1ce68ee0a0b96bf558b0638480897a6. 1000 fixtures, hashes natifs vérifiés ; 4 cibles, 2 fenêtres, 8 bras, 64 ajustements. TRAIN 355/720, DEV 365/731. Les enveloppes normalisées ne prouvent aucun parcours conjoint de marché ; leur intersection indique seulement une compatibilité géométrique.
 
| Actif / début DEV | LAST | COUNT | MIDCOUNT | INTERSECT | NARROW | JOINT | LAG | STAGGER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,968 % | 50,209 % | 51,935 % | 50,837 % | 51,154 % | 59,532 % | 52,520 % |
| ETH 2019 | 56,510 % | 53,396 % | 54,747 % | 54,003 % | 53,444 % | 55,775 % | 50,113 % | 51,739 % |
| XRP 2019 | 58,100 % | 56,689 % | 59,186 % | 56,395 % | 57,308 % | 60,083 % | 56,998 % | 55,641 % |
| LTC 2019 | 53,709 % | 53,724 % | 55,263 % | 53,724 % | 53,896 % | 52,928 % | 54,212 % | 53,168 % |
| BTC 2020 | 57,362 % | 59,011 % | 55,971 % | 59,369 % | 55,339 % | 57,346 % | 54,374 % | 54,169 % |
| ETH 2020 | 55,271 % | 55,506 % | 54,000 % | 55,506 % | 54,719 % | 55,064 % | 56,611 % | 55,326 % |
| XRP 2020 | 56,684 % | 57,538 % | 57,130 % | 57,683 % | 55,178 % | 54,331 % | 55,360 % | 54,706 % |
| LTC 2020 | 53,245 % | 51,533 % | 51,426 % | 51,663 % | 51,040 % | 52,496 % | 52,413 % | 51,771 % |

**BTC récent.** INTERSECT 59,369 % contre COUNT 59,011 %, delta 0,358 pp, borne -0,802 pp. 29 changements, réparations par classe 0/17, dégradations 11/1, exactitude brute +0,684 pp, soit cinq décisions nettes. Mais l'intervalle de gain croise zéro, 2019 ne confirme pas (51,935 contre 51,968 %). L'intersection contient 1 sur 679/731 dates BTC, vide une fois ; le signal directionnel est rare. Les trois champs combinés perdent face à COUNT. LAG BTC 2019 59,532 % (borne +1,236 pp vs COUNT) puis 54,374 % ; pas de transport.

**XRP : dépassement nominal uniquement.** JOINT 60,083 % en 2019 (borne delta COUNT +0,243 pp, raw +2,740 pp), mais 54,331 % en 2020/21 contre 57,538 % COUNT. Ne satisfait ni la borne absolue ni le transport. Pas de nouvel objectif secondaire validé. Aucun résultat confirmé à 60 %, aucun candidat promu, aucun retuning.

Agrégats par classe, NLL, comparaisons aux témoins décalés et support dans metrics.json. TWIN gelé non apparié. Données Bitstamp natives déjà présentes, recherche personnelle non commerciale, aucune réutilisation commerciale, donnée brute, décision individuelle ni poids publiés. Reproduire `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>` avec fichiers YYYY.json et hashes épinglés. Réserve 2022–26 fermée.
