# H1-851 · FLOWDEFECTION

**55,898 % sur 26 151 heures comparables**, contre **55,943 % pour CUT** (écart −0,045 point, IC 95 % par mois [−0,118 ; +0,020]). Sur les 43 800 origines, où CUT est conservé hors support, **55,687 % contre 55,714 %** ; 58 changements de décision. Aucun nouveau repère ni progrès établi vers 60 %.

Deux heures d'accord suivies d'une opposition entre le vote des mouvements minute Bitstamp et le déséquilibre d'agression Binance produisent 6 011 fermetures (23,0 % du support) contre 6 038 dans l'ordre inverse et 13 528 en oubliant l'ordre. Témoins sur la même intersection et avec entraînement long : inverse 55,906 %, sans ordre 55,896 %, flux brut 55,934 %, vote brut 55,943 %. Entraîner depuis les premières cotations Binance (11 874 heures) ne bat pas 2018 seul (8 612 heures) : 55,898 % vs 55,901 %. Les témoins utilisent les champs à leur propre fermeture, notamment l'accord final du témoin inverse. On mesure le mécanisme complet, pas l'ordre indépendamment des différences de fermeture.

53 archives vérifiées par CHECKSUM à partir du dépôt de données [Binance](https://github.com/binance/binance-public-data#klines) ; 38 166 heures exactement alignées retenues et 56 barres raccourcies, décalées ou non standard rejetées avant jointure, sans reporter leur flux sur l'heure suivante. Une différence d'agression en BTC/USDT n'est ni la direction du BTC/USD ni une mesure d'excès de demande toutes places. Échantillon de vérification 2019–2021 exploratoire, réserve 2022–26 fermée. Aucune conclusion de rentabilité.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/flowdefection_h1_851.py)

Rejouer depuis la racine, avec les sources Bitstamp épinglées sous input/ et les ZIP + CHECKSUM Binance spot BTCUSDT 1h épinglés dans metrics.json sous crossvenue02/. Commande :
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/flowdefection_h1_851.py local_flowdefection
```
Deux répliques identiques octet pour octet pour les agrégats et le fichier de prédictions privé. Fixtures : ordre, symétrie des comptes, signe zéro et fermeture invariante au suffixe.
