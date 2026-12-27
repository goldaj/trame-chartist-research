# Diffusion conservatrice sur l'hypercube des mots J+1

[Protocole préalable](PROTOCOL.md), `f11561ae89367121733a3c4512d2491debbd23f7`. 48 ajustements/rejeux, 327 680 comparaisons synthétiques de noyaux, colonnes massiques, symétrie, conservation par bit verrouillé et identités de mélange vérifiées. Deux exécutions identiques sur historique borné.

| TEST | LAST | BAG | WORD | DIFFUSE | LOCK-LAST | LOCK-FIRST | HALF-LAST | HALF-ALL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 (365) | 44,059 % | 55,986 % | 46,101 % | 45,171 % | 44,589 % | 45,121 % | 44,059 % | 50,000 % |
| 2016–2016 (366) | 53,068 % | 55,110 % | 55,110 % | 53,571 % | 53,251 % | 53,095 % | 53,068 % | 50,000 % |
| 2017–2017 (365) | 46,597 % | 47,288 % | 51,238 % | 51,177 % | 50,808 % | 51,929 % | 46,597 % | 50,000 % |
| 2018–2018 (365) | 55,632 % | 47,965 % | 51,689 % | 46,414 % | 49,197 % | 49,518 % | 55,632 % | 50,000 % |
| 2019–2019 (365) | 51,005 % | 53,794 % | 56,640 % | 54,296 % | 54,263 % | 55,343 % | 51,005 % | 50,000 % |
| 2020–2021 (731) | 57,362 % | 50,398 % | 49,830 % | 50,930 % | 50,679 % | 50,305 % | 57,362 % | 50,000 % |

**La calibration du mot exact s'améliore, pas la direction.** DIFFUSE réduit le NLL équilibré par rapport à WORD sur six fenêtres sur six (2015 : 1,200505→0,715600 ; 2020/21 : 0,771591→0,698489), mais aucune borne positive face à WORD ni aucun transport vs LAST. 2020/21 DIFFUSE 50,930 %, LOCK-LAST 50,679 %, LOCK-FIRST 50,305 % contre LAST 57,362 %. Les trois bornes vs LAST sont respectivement −10,249, −10,440 et −11,000 points. En 2017, LOCK-FIRST dépasse nominalement LOCK-LAST et DIFFUSE : protéger le bit le plus récent ne valide donc aucun avantage particulier. Une amélioration du score probabiliste ne suffit pas à traverser le seuil de décision.

**Contrôles structurels :** HALF-LAST reproduit la probabilité LAST à 1e−12 et exactement ses directions dans les six fenêtres, car les sept autres bits sont uniformisés indépendamment. HALF-ALL uniforme p=.5 donne 50 % BA dans toutes les fenêtres ; ni l'un ni l'autre n'est une nouvelle grammaire indépendante. Tous les bras calculés à prior uniforme dans l'alphabet complet puis projeté.

[Code](run.js) et [agrégats](metrics.json), deux sorties identiques. CSV Bitstamp 2012–21, lignes 1–3654 et FNV contrôlés. Dates historiques explorées ; TWIN gelé non apparié. Réserve 2022–26 fermée, aucun prix, poids, prévision individuelle ni ordre. Pas de promotion.
