# Concordance gap/corps inter-actifs · 30 décembre 2026

**Non promu.** Le contraste inter-actifs ne transporte pas un gain robuste vers BTC J+1. Réserve 2022–2026 fermée. [Gel préalable](PREREGISTRATION.md) (commit `b20da0ea6ede7e6d408a30104472cdbc130e8ce6`) ; [code](run.py), [agrégats](metrics.json), [contrôle supplémentaire des fixtures](fixture_sensitivity.py).

## Exécution

- 16 empreintes source exactes, 148 dates TRAIN, 365 + 731 dates de test par actif ; 188 préfixes; 328/328 BA du parent identiques. 48 nouveaux scores, 376 évaluations/rejeux au total.
- Deux exécutions CPU (Python 3.12.16, NumPy 2.3.5) de 18,175 et 18,813 s, sorties identiques bit pour bit, SHA-256 `3daee95eca4f2001046d2ec9533643850f037cd2341510185ea963854ab26f95`. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Agrégats publics seulement, sans prix ni prédictions par date.
- Les 6 561 fixtures gelées valident l'échange propre/tiers, le retournement et l'identité de différence mais **ne distinguent pas la rotation**, car la construction renverse le second demi-mot et annule ce contraste. Contrôle technique postérieur, sans réentraînement et sans changement du code gelé : deux motifs alternés répétés quatre fois, sans inversion de demi-mot, 6 561 cas, différences brutes 2 916 / 2 916 / 4 272, différences de classes 2 916 / 2 916 / 3 760. Ce n'est pas une nouvelle campagne de scores.

## Résultats

BA et borne appariée (points de pourcentage), support des deux classes mesuré sur TRAIN, R/D vs LAST.

|Actif|Fenêtre|Bras|BA %|b LAST|b COUNT|b rotation|R/D|Support|Plafond supporté %|
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
|BTC|2019–2019|PEER-GAP-OWN-BODY|49.079|-4.221|-5.143|-5.354|14/20|252/365|53.779|
|BTC|2019–2019|PEER-GAP-OWN-BODY-ROT|49.674|-6.908|-6.951|-4.323|72/78|296/365|52.583|
|BTC|2019–2019|OWN-GAP-PEER-BODY|50.756|-4.763|-5.194|-4.205|39/40|260/365|54.947|
|BTC|2019–2019|OWN-GAP-PEER-BODY-ROT|50.637|-3.504|-4.744|-4.618|26/29|230/365|52.388|
|BTC|2019–2019|CROSS-GAP-ASYM|51.005|0.000|-3.619|-4.482|0/0|258/365|60.064|
|BTC|2019–2019|CROSS-GAP-ASYM-ROT|51.285|-3.996|-4.257|-3.996|33/34|232/365|53.510|
|BTC|2020–2021|PEER-GAP-OWN-BODY|57.392|-2.621|-2.883|2.801|60/50|492/731|57.392|
|BTC|2020–2021|PEER-GAP-OWN-BODY-ROT|51.981|-8.266|-8.852|-8.069|104/148|564/731|57.362|
|BTC|2020–2021|OWN-GAP-PEER-BODY|54.206|-6.157|-6.618|-6.197|66/88|476/731|58.039|
|BTC|2020–2021|OWN-GAP-PEER-BODY-ROT|57.589|-2.293|-2.245|0.367|40/46|412/731|57.589|
|BTC|2020–2021|CROSS-GAP-ASYM|57.362|0.000|-2.303|0.815|0/0|459/731|57.362|
|BTC|2020–2021|CROSS-GAP-ASYM-ROT|54.700|-4.626|-5.604|-4.626|40/69|434/731|57.521|
|ETH|2019–2019|PEER-GAP-OWN-BODY|53.286|-5.965|-4.239|-5.726|11/24|209/365|58.726|
|ETH|2019–2019|PEER-GAP-OWN-BODY-ROT|53.717|-7.727|-3.789|-4.734|60/71|258/365|57.224|
|ETH|2019–2019|OWN-GAP-PEER-BODY|53.776|-5.683|-2.713|-4.981|42/53|228/365|56.510|
|ETH|2019–2019|OWN-GAP-PEER-BODY-ROT|54.209|-6.064|-2.440|-4.201|53/60|191/365|56.766|
|ETH|2019–2019|CROSS-GAP-ASYM|56.510|0.000|0.528|-0.953|0/0|240/365|56.901|
|ETH|2019–2019|CROSS-GAP-ASYM-ROT|55.404|-3.229|-1.535|-3.229|13/16|231/365|56.510|
|ETH|2020–2021|PEER-GAP-OWN-BODY|53.463|-4.226|-6.573|-1.732|49/52|509/731|55.271|
|ETH|2020–2021|PEER-GAP-OWN-BODY-ROT|51.956|-6.798|-8.669|-4.896|112/126|496/731|55.271|
|ETH|2020–2021|OWN-GAP-PEER-BODY|49.787|-9.071|-10.963|-7.982|97/128|485/731|55.408|
|ETH|2020–2021|OWN-GAP-PEER-BODY-ROT|54.025|-4.297|-6.570|0.908|92/110|397/731|56.085|
|ETH|2020–2021|CROSS-GAP-ASYM|55.271|0.000|-4.131|-1.915|0/0|483/731|55.272|
|ETH|2020–2021|CROSS-GAP-ASYM-ROT|55.684|-1.359|-3.719|-1.359|33/37|445/731|55.684|
|XRP|2019–2019|PEER-GAP-OWN-BODY|54.502|-6.118|-6.518|-5.821|27/45|248/365|59.110|
|XRP|2019–2019|PEER-GAP-OWN-BODY-ROT|56.938|-2.956|-2.925|-0.737|23/24|250/365|58.100|
|XRP|2019–2019|OWN-GAP-PEER-BODY|58.100|0.000|-1.278|-0.426|0/0|265/365|58.100|
|XRP|2019–2019|OWN-GAP-PEER-BODY-ROT|55.460|-5.764|-5.376|-5.764|31/36|184/365|58.100|
|XRP|2019–2019|CROSS-GAP-ASYM|55.219|-5.969|-5.153|-3.870|14/22|238/365|58.100|
|XRP|2019–2019|CROSS-GAP-ASYM-ROT|54.955|-7.110|-5.561|-4.478|63/71|251/365|58.522|
|XRP|2020–2021|PEER-GAP-OWN-BODY|53.639|-6.103|-5.652|-2.564|66/80|501/731|56.684|
|XRP|2020–2021|PEER-GAP-OWN-BODY-ROT|53.670|-5.151|-4.613|-2.665|23/49|493/731|56.841|
|XRP|2020–2021|OWN-GAP-PEER-BODY|56.684|0.000|-1.261|0.979|0/0|514/731|56.908|
|XRP|2020–2021|OWN-GAP-PEER-BODY-ROT|53.771|-5.157|-4.031|-5.157|38/65|367/731|56.684|
|XRP|2020–2021|CROSS-GAP-ASYM|55.570|-2.779|-3.150|0.197|37/50|467/731|56.684|
|XRP|2020–2021|CROSS-GAP-ASYM-ROT|51.483|-8.940|-7.646|-8.311|105/148|519/731|56.747|
|LTC|2019–2019|PEER-GAP-OWN-BODY|52.778|-3.741|-4.927|-3.570|20/24|193/365|54.272|
|LTC|2019–2019|PEER-GAP-OWN-BODY-ROT|53.056|-3.127|-4.522|-2.731|21/24|245/365|54.474|
|LTC|2019–2019|OWN-GAP-PEER-BODY|50.375|-8.512|-8.877|-9.207|73/85|339/365|54.700|
|LTC|2019–2019|OWN-GAP-PEER-BODY-ROT|54.527|-2.611|-3.826|-0.495|37/34|214/365|56.997|
|LTC|2019–2019|CROSS-GAP-ASYM|51.659|-7.243|-7.566|-4.170|48/56|235/365|54.257|
|LTC|2019–2019|CROSS-GAP-ASYM-ROT|50.128|-7.402|-8.078|-7.089|27/41|279/365|56.029|
|LTC|2020–2021|PEER-GAP-OWN-BODY|53.003|-2.151|-1.220|-3.066|44/41|396/731|53.245|
|LTC|2020–2021|PEER-GAP-OWN-BODY-ROT|53.644|-1.225|0.272|-1.893|40/33|460/731|53.702|
|LTC|2020–2021|OWN-GAP-PEER-BODY|49.236|-6.975|-5.697|-6.136|133/163|662/731|54.642|
|LTC|2020–2021|OWN-GAP-PEER-BODY-ROT|52.561|-3.456|-2.068|0.228|69/75|440/731|53.732|
|LTC|2020–2021|CROSS-GAP-ASYM|49.343|-7.300|-5.739|-6.797|109/132|503/731|54.292|
|LTC|2020–2021|CROSS-GAP-ASYM-ROT|52.462|-2.899|-2.073|-0.591|98/93|559/731|55.421|

### Lecture

- BTC 2020–21 PEER-GAP-OWN-BODY **57,392 %**, LAST 57,362 %, COUNT 57,365 %. Dix bonnes réponses brutes supplémentaires (60 réparations classe 1, 50 dégradations classe 0), mais ΔBA +0,030 pp, bornes appariées −2,621 / −2,883 pp. La rotation appariée se dégrade à 51,981 % ; borne vs rotation +2,801 pp ne démontre donc pas une amélioration utile vs les témoins simples. Plafond supporté 57,392 %, saturation du choix des cellules.
- BTC CROSS-GAP-ASYM 2019 plafond supporté **60,064 %**, mais BA réelle exactement LAST 51,005 % ; 258/365 support. En 2020–21 BA/plafond exactement LAST 57,362 %, 459/731 support. Cap rétrospectif non exploitable par simple détection du contraste.
- Maximum 58,100 % XRP OWN-GAP-PEER-BODY 2019, copie exacte du LAST, aucun gain. 0/48 bornes appariées positives vs LAST, 2/48 vs COUNT, 0/48 vs les deux, 0/48 BA ≥60 %, 1/48 plafonds supportés ≥60 %, 6/48 copies exactes LAST. Aucun élément pour ouvrir la réserve. Les dépendances de marché observées ne constituent pas une relation causale chronologique; ordre intrajournalier indéterminé par OHLC.
