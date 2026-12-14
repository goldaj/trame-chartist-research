# J+1 — Le filtre chronologique refuse le couplage avant MONITOR

Toutes les décisions d’admission sont prises dans TRAIN. L’année à gauche ajuste la tête, celle à droite contrôle la précision équilibrée.

| Champ | 2013→2014 | 2014→2015 | 2015→2016 | Signe des pentes |
|---|---:|---:|---:|---|
| Couplage prix–volume signé | 50,779 % | 52,005 % | 52,644 % | +, −, − |
| Volumes tournés | 50,000 % | 49,816 % | 46,154 % | 0, +, − |
| Rendements absolus | 45,382 % | 50,134 % | 51,763 % | −, +, + |
| Ordre temporel | 48,847 % | 49,098 % | 49,840 % | +, −, − |

Le candidat et les trois témoins échouent à dépasser **strictement 52 % et garder un signe stable** sur leurs trois transferts. TWIN est conservé sans chercher un autre seuil. Aucune étiquette 2021 ouverte, aucun nouveau score en MONITOR. Même si c'est un écran conservateur, le rejet est observable sans revenir sur le score de 2021. Ces transferts ne sont pas un test de significativité et ne démontrent pas l'absence de signal dans tous les régimes.

Gel `18c34e20ef31897a4d701e8033064b0919129e8e`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2013.gz BITSTAMP_2014.gz BITSTAMP_2015.gz BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy, scikit-learn). SHA et UTC vérifiés, empreintes MONITOR seulement dans ce chemin, aucune cible réservée ni résultat par origine publié.
