# H+1 — La rotation de l’initiative et de la taille ne devance pas CUT

**54,491 % contre 55,781 %** pour CUT sur **2 151 heures appariées**. Le flux agrégé fait 54,120 % ; avec les deux moitiés mais sans leur ordre, 53,981 %. La version ordonnée gagne +0,510 point sur le témoin sans ordre (IC95 % par blocs [−0,017 ; +1,077] point) mais reste sous CUT (−1,290 point, IC95 % [−2,911 ; +0,379] points). Elle change 411 décisions de CUT. L'écart à CUT est surtout porté par novembre 2021 (52,060 % contre 55,299 %) ; aucun des trois novembres ne passe devant CUT. Cela n'exclut pas un gain avec un vrai flux transactionnel signé ou un signal distinct : ici la « taille » est uniquement volume/nombre de transactions sur des bougies agrégées.

TRAIN : 1 431 heures de novembre 2017–18. Rejeu identique octet pour octet ; 45 blocs de deux jours sur MONITOR, ne couvrant que trois novembres, et aucune réserve ouverte. Étalon global inchangé. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques et empreintes](metrics.json).

Depuis la racine du miroir de recherche avec entrées et prévisions CUT épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python <chemin>/run.py`. Le code ne publie que des agrégats.
