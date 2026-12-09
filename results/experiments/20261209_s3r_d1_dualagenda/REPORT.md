# D1-844 · DUALAGENDA
Le token reçoit une deuxième date publique calculée à l’avance : le [quatrième mardi à 13 h New York](https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm) pour le bulletin H.6 de la Fed. La [transition du format hebdomadaire au mensuel](https://www.federalreserve.gov/releases/H6/20201231/h6.pdf) a été annoncée avant 2021 ; le calendrier n’est pas assimilé à un nouveau mois publié, notamment au raccord de février. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/dualagenda_d1_844.py) · [Agrégats](metrics.json).

Sur les mêmes **274 transitions** d’avril–décembre :
- M2 : **9 dates qualifiées sur 9** repérées, contre **0/9** sans le calendrier ; en décalant la règle d’un jour, **0/9** dans chaque sens. Sa perte d’état passe de **0,384 à 0,122 bit/jour**. Les trois nouvelles éditions ayant le même contenu discrétisé que la précédente restent des mises à jour.
- En associant [la règle CPI](../20261209_s3r_d1_worldcalendar/REPORT.md), **17/17** mises à jour qualifiées repérées et une annonce CPI prévue mais dont le chiffre original manque au corpus (décembre). La perte moyenne des cinq blocs donne **1,790** contre **1,855 bit/bloc** sans agenda et **1,843** avec CPI seul.
- Les deux calendriers ne changent pas les **six tokens complets exacts**, ni le **zéro sur 17** aux jours d’annonce. Ils renseignent le « quand », pas le « quoi ». Les délais d’une heure et de 90 minutes sont des règles de qualification distinctes de la réception effective.

Aucun modèle ou réentraînement de contenu nouveau. Reproduction du score CPI seul et du témoin avant fusion, deux replays privés et agrégés identiques, aucune prévision individuelle publiée. Précision directionnelle BTC non lue, réserve fermée.
