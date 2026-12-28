# Accord des signes des pairs au même jour de semaine — J+1

**Verdict : pas de gain transporté.** Protocole avant fit 1128a157c3de0d5ff58500be58d88ba3d37fc356. 16 SHA, 64 combinaisons exhaustives, dix états, identité de marges vérifiée sur les origines. Erreur de normalisation ≤2,23e−16. 72 évaluations, 2 exécutions identiques (SHA agrégat 30b6b44c01a98a3a6bb848c1156d95212b7810a2aaace5d802e3227bbe8a54e3). TRAIN 326/691, DEV 365/731 par actif, même support. Réserve fermée.

| Actif | Période | LAST | COUNT | WEEKDAY | AGREEMENT7 | JOINT7 | JOINT1 | JOINT6 | JOINT8 | ROT7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51.005 % | 51.968 % | 55.427 % | 50.506 % | 49.144 % | 50.775 % | 52.201 % | 50.457 % | 49.144 % |
| BTC | 2020–2021 | 57.362 % | 59.011 % | 55.171 % | 57.650 % | 58.796 % | 52.340 % | 54.987 % | 54.234 % | 58.646 % |
| ETH | 2019–2019 | 56.510 % | 53.396 % | 51.935 % | 51.221 % | 51.505 % | 51.711 % | 54.864 % | 53.777 % | 50.613 % |
| ETH | 2020–2021 | 55.271 % | 55.506 % | 53.807 % | 56.072 % | 56.460 % | 56.251 % | 53.323 % | 56.958 % | 56.391 % |
| XRP | 2019–2019 | 58.100 % | 56.689 % | 54.253 % | 57.489 % | 58.009 % | 55.732 % | 52.406 % | 55.407 % | 57.021 % |
| XRP | 2020–2021 | 56.684 % | 57.029 % | 56.783 % | 54.679 % | 53.390 % | 55.696 % | 55.231 % | 56.333 % | 53.505 % |
| LTC | 2019–2019 | 53.709 % | 54.332 % | 52.065 % | 52.267 % | 51.532 % | 53.889 % | 51.261 % | 50.961 % | 51.794 % |
| LTC | 2020–2021 | 53.245 % | 51.533 % | 51.774 % | 53.832 % | 53.458 % | 51.731 % | 50.099 % | 53.726 % | 53.184 % |

### Lecture
- BTC 2020/21 JOINT7 58,796 % vs COUNT 59,011 % (51 réparations/57 dégradations, borne −2,885 pp). Les retards 6 et 8 sont inférieurs (bornes appariées +0,909/+1,134 pp face à ces témoins) ; toutefois ROT7 58,646 % est presque identique, neuf décisions distinctes, borne −0,529 pp face à ROT7. 503/548/548/39 états différents des retards 1/6/8 et de la rotation, sur 731 jours. Le retard 7 n'apporte donc pas de gain établi par rapport à la base ni à son identité permutée.
- BTC 2019 JOINT7 49,144 % et vecteur identique ROT7 ; les retards 6/8 ne confirment pas l'avantage du lot récent.
- LTC 2020/21 AGREEMENT7 53,832 % vs COUNT 51,533 %, 58R/38H mais borne −0,323 pp ; JOINT8 53,726 % borne −0,027 pp, témoin adjacent rival. Aucun bras ajouté n'a de borne positive vs LAST sur les huit fenêtres.
- Le décompte de signes et de recouvrements reste un état de bougies terminées, non un signal de transaction. Pas de preuve d'une saisonnalité indépendante, de cause ni de rentabilité. CUT/TWIN non appariables ; pas de promotion.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Une seule thread CPU ; deux replays ne sont pas une validation externe. Données et prédictions par origine non publiées.
