# H1 · La boucle prix-volume ne dépasse pas le témoin sans volume

Sur **8 760 heures** de 2021, **CUT 53,807 %**, boucle signée **53,728 %**, boucle avec rotation du volume **53,544 %**, boucle rendement/amplitude sans volume **53,739 %**. Le candidat répare 26 erreurs et en ajoute 33. Son delta face à CUT est d’environ −0,079 point, intervalle par blocs [−0,214 ; +0,067] point. Le témoin sans volume fait légèrement mieux et reste sous CUT.

Les flux sont centrés et normalisés séparément sur le bloc connu ; la fixture vérifie invariance d’échelle et inversion du signe à réversion commune. Le score ne mesure pas un flux agressif : Bitstamp M1 ne sert ici qu’au volume total. Toute fenêtre incomplète garde le repère (4 en TRAIN, aucune en MONITOR). Marge d’une heure avant origine, aucune donnée réservée ni nouveau seuil choisi sur MONITOR.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 3600 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).