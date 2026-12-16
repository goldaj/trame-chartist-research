# BTC J+1 : l’ordre des mouvements ne bat ni TWIN ni le témoin mélangé

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur **1 461 jours communs** en 2018–2021, l’aire signée de six mouvements de quatre heures atteint **50,700 %** de précision équilibrée, contre **54,014 %** pour TWIN (−3,314 points), **50,808 %** pour l’aire non signée et **51,152 %** pour le témoin mélangé. Elle corrige 341 erreurs et en introduit 360. L’intervalle apparié à 95 % du gain contre TWIN, par blocs de sept jours, est **[−5,922 ; −0,601] points**.

| Lot | TWIN | Base sans aire | Non signée | Ordonnée | Mélangée |
|---|---:|---:|---:|---:|---:|
| 2018 | 49,917 % | 50,563 % | 50,285 % | 50,195 % | 50,751 % |
| 2019 | 52,500 % | 51,013 % | 51,844 % | 49,716 % | 52,291 % |
| 2020 | 56,652 % | 50,534 % | 50,534 % | 50,079 % | 52,555 % |
| 2021 | 55,698 % | 49,214 % | 49,495 % | 51,475 % | 47,651 % |
| Total | 54,014 % | 50,592 % | 50,808 % | 50,700 % | 51,152 % |

La couverture des clôtures minute exactes est de 100 %. La dernière clôture de la fenêtre arrive au plus tard 60 secondes avant l’origine ; la vérification séparée de l’aire à partir de la trajectoire cumulée précède l’ouverture des labels MONITOR. Les bras sont entraînés sur **364 jours** de 2017, en écartant un label non encore disponible à la première origine MONITOR avec la règle conservatrice de clôture. Tous les bras utilisent le seuil TWIN d’origine (`probabilité > prior`). La permutation fixe des six cases est [1,3,2,5,0,4], indexée à partir de zéro, et garde les grandeurs de base inchangées.

**Pas de gain directionnel selon le protocole.** Beaucoup de décisions changent, sans sélectionner les bonnes corrections. Pas d’ajustement supplémentaire sur ce lot, ni accès à la réserve 2022–2026. Rejouer `OPENBLAS_NUM_THREADS=1 python3 run.py DOSSIER_BITSTAMP_M1 REFERENCE_TWIN`, avec la référence Daily39 épinglée et les six empreintes annuelles dans les agrégats.