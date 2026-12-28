# Vote d'efficacité des chemins des pairs — monde J+1
Protocole bc0dbcc5acd5b08ab5745b913ee091087a448829. 6561 fixtures, hashes natifs vérifiés ; 4 cibles, 2 fenêtres, 8 bras, 64 ajustements. TRAIN 355/720, DEV365/731. Les variations log restent des nombres flottants, non des identités exactes aux frontières.
 
| Actif / début DEV | LAST | COUNT | SIGN-EFF | EFF | STRONG | JOINT | RECENT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 % | 51.968 % | 50.557 % | 50.358 % | 54.993 % | 50.075 % | 53.367 % | 51.805 % |
| ETH 2019 | 56.510 % | 53.396 % | 55.157 % | 53.090 % | 52.240 % | 52.032 % | 49.759 % | 53.874 % |
| XRP 2019 | 58.100 % | 56.689 % | 51.689 % | 54.804 % | 54.321 % | 53.741 % | 54.834 % | 51.124 % |
| LTC 2019 | 53.709 % | 53.724 % | 54.347 % | 53.498 % | 52.140 % | 52.695 % | 50.300 % | 54.077 % |
| BTC 2020 | 57.362 % | 59.011 % | 54.877 % | 52.742 % | 51.077 % | 52.414 % | 54.712 % | 51.298 % |
| ETH 2020 | 55.271 % | 55.506 % | 54.014 % | 55.576 % | 53.751 % | 55.894 % | 54.138 % | 54.553 % |
| XRP 2020 | 56.684 % | 57.538 % | 55.525 % | 56.613 % | 57.119 % | 56.148 % | 52.122 % | 56.073 % |
| LTC 2020 | 53.245 % | 51.533 % | 54.963 % | 53.051 % | 52.832 % | 52.699 % | 51.544 % | 55.546 % |

**Conclusion.** BTC EFF52,742 % vs COUNT59,011 % sur 731 jours (−54 prévisions nettes, borne −10,530 pp). SIGN-EFF54,877 %, malgré 616/731 votes différents ; STRONG51,077 %, JOINT52,414 %, RECENT54,712 %. Le signal n'améliore pas la direction dans les deux fenêtres. Sur LTC, SIGN-EFF54,963 et LAG55,546 % contre COUNT51,533 % en 2020/21 ont des bornes positives vs COUNT (+0,329/+0,838 pp), mais LAST53,245 % reste un témoin plus fort et 2019 ne confirme pas. Ces valeurs isolées n'établissent ni transfert d'actif ni promotion. ETH JOINT55,894 vs COUNT55,506 sans borne positive, XRP inférieur à COUNT. Aucun 60 % confirmé, aucun retuning.
 
Agrégats par classe, NLL et support dans metrics.json. TWIN gelé non apparié. Données Bitstamp natives déjà présentes, recherche personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. Reproduire `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>` avec fichiers YYYY.json et hashes épinglés. Réserve 2022–26 fermée.
