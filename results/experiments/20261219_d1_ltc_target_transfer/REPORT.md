# Transfert BTC→LTC : le signal simple ne passe pas
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes](metrics.json). 724 jours d'entraînement et 731 jours d'évaluation appariés. Contrôle exact Bitstamp BTC/USD sur les labels gelés, cible LTC/USD séparée. Entrées retardées d'un jour minimum.

| Cible | Logistique native | Apprise sur l'autre actif | Persistance retardée | TWIN gelé |
|---|---:|---:|---:|---:|
| LTC/USD | 49,84 % | 47,75 % | 47,58 % | sans objet |
| BTC/USD | 48,98 % | 49,25 % | 51,19 % | 56,32 % |

Le transfert fait −2,09 points sur LTC par rapport au modèle natif, borne inférieure −5,33 points. Le transfert réciproque ne bat pas TWIN (−7,06 points sur les mêmes jours). Il ne s'agit pas d'une réserve indépendante, même pour LTC, car les dates coïncident et les actifs peuvent réagir aux mêmes conditions. Le test met en cause ce transfert de trois attributs retardés, pas un effet universel de LTC. Aucun modèle promu ; rien lu dans la réserve.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 LTC_2018_21 TWIN.npz` avec archives journalières natives Bitstamp et banque gelée. Deux sorties identiques : `344bc9f057870ef8f6cd50d23e94a9ca92070b0bb95a99faa4f8513e06500132`.