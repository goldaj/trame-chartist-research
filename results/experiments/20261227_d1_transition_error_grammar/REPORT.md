# Grammaire des transitions J+1

Protocole [préenregistré](PROTOCOL.md) au commit `3a4b6dc46f8191c13a4c9b272f8f990ee4462250`. 48 ajustements/rejeux, deux exécutions identiques, fixture bijective 16 mots valide. Le signe courant et le mot de transitions contiennent exactement la même information que le mot de signes de longueur correspondante. SIGNS3 et TRANS2 ont des décisions identiques sur les six fenêtres, comme prévu. La compression effective est dans POOL (mutualisation entre orientations), pas le simple changement d'alphabet.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne Δ vs LAST 2020/21 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 46,597 | 44,368 | 51,005 | 57,362 | 0,000 |
| SIGNS3 | 45,321 | 48,242 | 47,445 | 48,949 | 50,841 | 48,846 | -13,698 |
| TRANS2 | 45,321 | 48,242 | 47,445 | 48,949 | 50,841 | 48,846 | -13,698 |
| TRANS3 | 48,711 | 53,590 | 49,380 | 51,843 | 49,992 | 52,177 | -9,013 |
| RUN | 45,504 | 49,991 | 48,580 | 47,579 | 50,389 | 53,302 | -7,064 |
| POOL-RUN | 45,267 | 50,046 | 50,894 | 50,985 | 48,340 | 49,690 | -11,281 |
| POOL3 | 45,797 | 50,366 | 51,062 | 50,384 | 47,127 | 49,690 | -11,281 |
| ONLINE-POOL3 | 45,848 | 49,341 | 52,044 | 50,664 | 49,437 | 53,036 | -7,490 |

BA en %. 2015–18 quelques gains face à un LAST très faible, sans transport en 2019–21. Notamment TRANS3 53,590 % en 2016 vs LAST46,932 (borne +0,466 pp) ; ONLINE-POOL3 52,044 % en 2017 vs46,597 (borne+1,900). En 2020/21 RUN atteint53,302 % (108 réparations/137 dommages), ONLINE-POOL3 53,036 % (95/147) contre LAST57,362 %. POOL3 et POOL-RUN ont les mêmes scores et mêmes comptes de bascules/réparations/dommages vs LAST, mais l'égalité de leurs vecteurs n'a pas été vérifiée. Le retour réel après clôture améliore le POOL3 gelé en 2020/21, pas le témoin simple. La cible direction reste inchangée, pas de prédiction réévaluée. Référence TWIN 56,317 % non appariée, réserve fermée, pas de promotion. L'espace de mots de transition ne fournit pas de source indépendante ; l'invariance et la déduplication d'alias sont utiles pour éviter de multiplier des grammaires équivalentes.

[Métriques](METRICS.json) · [Code](runner.js) ; Node.js avec CSV épinglé tronqué avant 2022. Aucune donnée individuelle publiée.
