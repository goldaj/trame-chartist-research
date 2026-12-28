# Vitesse des suites signées des pairs — J+1

**Verdict : aucune amélioration transportée.** Protocole 086026c94b4130db287f98ba16b06d1d3ff3bd72. Seize SHA vérifiés, 64 combinaisons exhaustives, 10 états, cohérence des marges vérifiée, erreur de normalisation ≤4,45e−16. 64 évaluations, deux sorties identiques (SHA agrégat 5734e42c147f87e30edda28b010448fbc1e857e88ddd3aba04613dcae9ce0673). TRAIN 326/691, DEV 365/731 par actif. Réserve fermée.

| Actif | Période | LAST | COUNT | FASTCOUNT | JOINTFAST | JOINTAGE | JOINTNOW | LAGFAST | ROTFAST |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51.005 % | 51.968 % | 52.783 % | 52.783 % | 50.775 % | 52.682 % | 51.638 % | 52.799 % |
| BTC | 2020–2021 | 57.362 % | 59.011 % | 54.402 % | 54.650 % | 52.340 % | 54.840 % | 50.394 % | 53.771 % |
| ETH | 2019–2019 | 56.510 % | 53.396 % | 52.133 % | 53.289 % | 51.711 % | 55.532 % | 49.769 % | 53.328 % |
| ETH | 2020–2021 | 55.271 % | 55.506 % | 54.371 % | 53.557 % | 56.251 % | 53.556 % | 54.125 % | 54.178 % |
| XRP | 2019–2019 | 58.100 % | 56.689 % | 55.973 % | 56.229 % | 55.732 % | 55.694 % | 56.591 % | 55.603 % |
| XRP | 2020–2021 | 56.684 % | 57.029 % | 56.717 % | 56.298 % | 55.696 % | 55.166 % | 55.235 % | 56.801 % |
| LTC | 2019–2019 | 53.709 % | 54.332 % | 50.976 % | 50.473 % | 53.889 % | 50.480 % | 50.736 % | 50.713 % |
| LTC | 2020–2021 | 53.245 % | 51.533 % | 49.002 % | 49.458 % | 51.731 % | 49.452 % | 51.441 % | 49.131 % |

### Lecture
- BTC 2019 JOINTFAST 52,783 % vs COUNT 51,968 % (44R/41H borne −2,187 pp), exactement même BA FASTCOUNT ; ROTFAST52,799 %. Récent JOINTFAST54,650 % vsCOUNT59,011 % (96R127H borne −8,333 pp), JOINTNOW54,840 %. 522/192/401/72 états différents de AGE/NOW/LAG/ROT (731 jours). Le champ représente une vitesse réelle distincte mais ne bat pas le niveau instantané en direction.
- Le témoin âge≥2 est exactement accord du signe avec le précédent, comme attendu ; il reproduit les agrégats JOINT1 du [pilote précédent](../20261228_world_peer_same_weekday_sign_agreement/REPORT.md). Les sorties d'âge ne doivent pas compter pour une nouveauté. À âge 1, FAST=NOW, vérifié pour chaque actif.
- Les quatre autres bras ne donnent aucune borne positive vs COUNT dans les huit combinaisons. Pas de preuve de transport ni de gain dans les autres actifs. L'étalon moyenne antérieure peut chevaucher la suite déjà passée, ce qui ne constitue pas une information future mais limite l'interprétation de contraste. C'est une représentation de bougies terminées, aucune affirmation de causalité ou de profit.
- Les références CUT/TWIN ne sont pas appariables ; aucune promotion et aucune ouverture de réserve.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux exécutions du même code ne sont pas une réplication indépendante ; données/prédictions par origine non publiées.
