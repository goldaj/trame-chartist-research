# Accélération signée des rendements des pairs — J+1

**Verdict : aucun gain transporté.** Comparaison exploratoire préenregistrée au commit fd4031fddd690c062c66be3d4ef9eb1e5a3617de. Seize SHA vérifiés, 216 configurations légales testées, 10 états conditionnels, erreur de normalisation ≤2,23e−16. 64 évaluations, deux exécutions identiques (SHA de l'agrégat 6e997c9c8197153d3c4290a5c30d9461a14c003f5f0eade696dd51e6786cad0a). 326/691 TRAIN, 365/731 origines test par actif ; 2019 et 2020/21, réserve fermée.

| Actif | Période | LAST | COUNT | ACCELCOUNT | OWN-ACCEL | PERSISTCOUNT | ACCEL-RES | LAG | ROT |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51.005 % | 51.968 % | 50.923 % | 51.638 % | 49.080 % | 51.638 % | 54.563 % | 51.388 % |
| BTC | 2020–2021 | 57.362 % | 59.011 % | 57.285 % | 55.526 % | 52.248 % | 50.606 % | 54.301 % | 51.837 % |
| ETH | 2019–2019 | 56.510 % | 53.396 % | 51.162 % | 53.601 % | 51.045 % | 49.623 % | 54.580 % | 47.723 % |
| ETH | 2020–2021 | 55.271 % | 55.506 % | 55.962 % | 55.092 % | 54.926 % | 54.595 % | 54.015 % | 54.650 % |
| XRP | 2019–2019 | 58.100 % | 56.689 % | 59.404 % | 57.270 % | 55.068 % | 56.033 % | 51.471 % | 55.988 % |
| XRP | 2020–2021 | 56.684 % | 57.029 % | 54.646 % | 56.822 % | 57.516 % | 55.276 % | 56.761 % | 55.805 % |
| LTC | 2019–2019 | 53.709 % | 54.332 % | 55.308 % | 54.962 % | 54.152 % | 52.890 % | 52.680 % | 54.227 % |
| LTC | 2020–2021 | 53.245 % | 51.533 % | 50.568 % | 54.793 % | 51.885 % | 51.188 % | 53.021 % | 51.740 % |

### Lecture
- BTC récent : ACCELCOUNT 57,285 % vs COUNT 59,011 %, 61 réparations/72 dégradations, borne appariée −4,521 pp. ACCEL-RES 50,606 % (106/169, borne −11,831 pp), et ROT 51,837 %. 85/731 résidus changent par rotation ; 232/731 sans pair persistant. Ce dernier événement est un résultat d'information (support), pas une abstention. L'ajout d'une accélération n'est pas réductible à la seule direction mais ne fournit pas d'amélioration.
- XRP 2019 ACCELCOUNT 59,404 % vs COUNT 56,689 %, 35/25 et borne −0,215 pp ; retombe à 54,646 % contre 57,029 % sur 2020/21.
- LTC 2020/21 OWN-ACCEL 54,793 % vs COUNT 51,533 %, 73/47, borne +0,876 pp ; mais face à LAST 53,245 %, borne −1,279 pp, et 2019 ne confirme pas. Aucun bras ajouté n'a une borne positive face à LAST sur les huit fenêtres.
- Aucune identification d'ordre de marché, de macro ou de cause ; ces signaux sont des états de bougies terminées. Deux relectures du même code ne sont pas des validations indépendantes. Les scores gelés CUT/TWIN ne sont pas appariables ; pas de promotion, de sélection de réserve ni de conclusion financière.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Rejouer avec Python/NumPy, un thread CPU, les six dossiers de données natifs épinglés dans le programme. Seuls agrégats et code sont publiés.
