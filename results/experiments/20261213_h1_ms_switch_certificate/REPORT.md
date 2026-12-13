# H1 · Ponctuation de signe par paquet milliseconde

[Protocole avant analyse](PROTOCOL.md) · [code](check.py). Rejeu : `python check.py BTCUSDT-trades-2021-11-01.zip` avec l'empreinte officielle adjacente. Le jour a 1 472 636 exécutions, 929 280 groupes, un laissé de côté faute de prédécesseur. IDs contigus, millisecondes croissantes, signes de l'initiateur provenant de buyer-maker inversé. Les cas synthétiques de longueur ≤7 valident la classification à partir des comptes.

| Seuil | Vérité par ID atteint | Incertains avec précédent exact | Incertains si le précédent est un ensemble | Erreurs du tri signé avec précédent exact |
|---:|---:|---:|---:|---:|
| 1 | 367 508 | 0 | 5 481 | 0 |
| 2 | 3 003 | 5 702 | 5 702 | 2 811 |

Les 5 702 groupes mixtes représentent **0,61 %** des 929 279 groupes éligibles. Pour le seuil 2 tous sont ambigus, et le tri signé donne la mauvaise décision pour **49,30 %** d'entre eux. Le seuil 1 est certifiable à partir des comptes avec le dernier signe exact ; si le paquet précédent est mixte et que l'on ne retient que ses comptes, le verdict reste inconnu sur **0,59 %** des groupes. Aucune contradiction sur les cas certifiés. Les cas indécidables sont laissés inconnus, sans les classer comme absences.

Cette expérience groupe les transactions brutes sur des timestamps de marché et utilise l'ID comme témoin d’ordre, pas comme preuve d'un flux reçu à temps. Le témoin trié conserve comptes et frontière de paquet. Une seule journée, labels non lus, aucune performance directionnelle. SHA-256 `730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145`.