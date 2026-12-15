# WORLD : le benchmark de valorisation GLD change le 20 mars 2015

[Protocole](PROTOCOL.md) · [rejeu](check.js) · [comptes](metrics.json).

L’ancien **London Gold Fix** cesse le 19 mars 2015. Le [communiqué du sponsor GLD du 19 mars](https://www.sec.gov/Archives/edgar/data/1222333/000119312515099427/d893578dex991.htm) fixe l’adoption au **20 mars à 15 h 30 GMT** et l’[avenant de la fiducie](https://www.sec.gov/Archives/edgar/data/1222333/000119312515099427/d893578dex415.htm) formalise la substitution. Le [nouveau benchmark](https://www.lbma.org.uk/articles/the-new-lbma-gold-price-successfully-launched-on-20th-march-2015) utilise une enchère électronique administrée par ICE Benchmark Administration. Le [10-Q d’époque](https://www.sec.gov/Archives/edgar/data/1222333/000119312515174230/d891666d10q.htm) distingue l’ancienne méthode (séance de l’après-midi à Londres) de la valorisation à partir du PM de la nouvelle méthode ou du cutoff new-yorkais.

Sur cette date, Londres est en GMT et New York déjà en heure d’été. Le départ nominal de l’enchère à 15 h Londres correspond à **11 h New York**, l’heure d’effet annoncée à **11 h 30**, et le cutoff à **midi**. Ces repères ne donnent pas l’heure effective de publication de l’enchère ni de la NAV, et le sponsor n’a pas annoncé une nouvelle heure d’ouverture de GLD.

Pour TRAME : qualifier le métal de valorisation avec `LondonFix` ou `LBMA_IBA`, avec une frontière explicite au 20 mars. Un rendement de valorisation traversant 19–20 mars mélange deux conventions ; le conserver sous drapeau ou l’écarter dans un contrôle de sensibilité, sans recalculer la cotation négociée de GLD ni effacer le rendement effectué sur sa bourse. Aucun prix licencié ni score marché ajouté ; réserve fermée.
