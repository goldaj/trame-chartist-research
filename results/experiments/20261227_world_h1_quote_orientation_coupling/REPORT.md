# H+1 : l'association inverse est commune aux deux numéraires, la cotation propre reste meilleure

[Protocole avant fit](PROTOCOL.md) · [Code](runner.py) · [Agrégats](metrics.json). 12 archives natives Bitstamp BTC/USD et BTC/EUR, SHA contrôlés, 4344 h chacune Jan–Juin 2018. TRAIN Q1 2157 et TEST Q2 2181, origines contiguës séparées. Pas de donnée Binance, deux replays identiques, SHA256 `baea8614f81cd82164aaa41917b695e25b6fd8401adb5c32a3d9274a182627cc`. Fixtures échelle et suffixe passées. Signaux simultanés interprétés comme diagnostics de synchronisation des archives, pas comme garantie de disponibilité réelle. Cibles distinctes, pas de substitution EUR à USD.

| Cible | LAST | OTHER-FRESH | JOINT-FRESH | COMMON-FRESH | OTHER-LAG | JOINT-LAG |
|---|---:|---:|---:|---:|---:|---:|
| USD | 57,193 | 54,542 | 56,156 | 55,609 | 53,670 | 57,193 |
| EUR | 55,011 | 53,991 | 55,011 | 54,305 | 52,340 | 55,011 |

BA en %. Signes courants différents 329/2181 (15,085 %) ; même nombre de désaccords de cible à t+1, sans en déduire qu'ils sont les mêmes cas. JOINT-LAG exactement LAST sur les deux cibles, JOINT-FRESH exactement LAST pour EUR et en retrait sur USD. Aucun bras ne dépasse LAST. Sur USD, OTHER-FRESH 136 réparations et193 dommages, borne −4,124 pp ; le score fusionné COMMON-FRESH 55,609 % ne bat pas le signal propre. 

## Association de signe (différence de probabilité conditionnelle, en pp)

| Cible et source du signe | TRAIN effet [borne 24h] | TEST effet [borne 24h] |
|---|---|---|
| USD / LAST | -10,246 [-14,056 ; -6,287] | -14,386 [-18,622 ; -10,178] |
| USD / OTHER-FRESH | -9,600 [-13,584 ; -5,855] | -9,087 [-13,408 ; -4,743] |
| USD / OTHER-LAG | -3,200 [-7,917 ; 1,616] | -7,343 [-11,761 ; -3,103] |
| EUR / LAST | -10,829 [-14,603 ; -7,195] | -10,022 [-13,742 ; -6,098] |
| EUR / OTHER-FRESH | -10,152 [-14,122 ; -6,357] | -7,980 [-12,542 ; -3,663] |
| EUR / OTHER-LAG | -3,014 [-7,323 ; 1,176] | -4,677 [-9,364 ; -0,366] |

Les signes propres et croisés contemporains présentent des associations négatives dans les deux devises et les deux périodes ; la borne 168h confirme le même constat. Le signe croisé retardé est incertain en TRAIN pour les deux devises (intervalles traversant zéro), bien que négatif en TEST. Ne pas choisir ce décalage après coup. En TEST, l'inversion propre USD −14,386 pp contre −9,087 pp avec signe EUR ; l'inversion propre EUR −10,022 pp contre −7,980 avec signe USD. Cela soutient une composante commune, mais l'effet est plus fort sur la cotation qui définit la cible. Sur les 329 cas désaccord, LAST USD rappelle 51,6 % des non-hausses et65,5 % des hausses ; EUR 61,6 % et46,4 %. Les dénominateurs et contributions globales sont dans les métriques. Ne pas construire un filtre symétrique sans transport.

**Conclusion :** la relation inverse est reproduite sur deux numéraires de la même place, pas sur deux marchés indépendants ; on ne peut pas attribuer causalement cet effet au spread ni exclure des effets de clôture/numéraire. Les informations jointes testées ne dépassent pas LAST. Éviter de retuner ce lot ; chercher une source qui permettrait de distinguer la partie commune et la partie locale. CUT historique non apparié, aucun modèle promu, aucun 60% confirmé, réserve intacte. Aucune valeur brute ni prévision publiée.
