# J+1 · Milieu et clôture s’opposent trop rarement pour étayer un gain

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Deux transitions consécutives où le milieu et la clôture se déplacent durablement en sens opposés : **22/366** origines en 2020 et **28/364** en 2021. Déséquilibre contre le sens clôture 13/18 fois. Le TRAIN long fournit 61 émissions ; le TRAIN récent 22 seulement, **sous le minimum fixé à 40**, aucun fit de cette variante.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | 55,838 % |
| Signe clôture | 56,135 % | 55,289 % |
| Déséquilibre signé | 56,696 % | 55,838 % |
| Amplitude clôture | **57,314 %** | 55,594 % |
| Amplitude milieu | 56,990 % | 55,301 % |
| Âge | 57,167 % | **56,107 %** |

Le déséquilibre signé ne change aucune direction ; le témoin âge apporte deux corrections puis une, sans dommage, et **borne basse nulle** chaque année (certains tirages n’ont aucun cas modifié). L’amplitude de clôture perd en 2021. C’est une couverture faible et des éléments descriptifs, pas une amélioration confirmée. Ne pas assouplir la règle après lecture pour faire passer le seuil. UTC et prefix vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas individuel ni réserve.
