# BTC J+1 — l'ordre des mèches hautes et basses ne gagne pas

[Protocole](PROTOCOL.md) enregistré avant calcul au commit `ea1712190ccdefc2858596ca84ea751d7fe6714e`. Ajustement sur 1 092 jours BTC Bitstamp 2017–19, test exploratoire sur 731 jours 2020/21 (cibles vérifiées à partir des clôtures, aucun accès à la réserve 2022–26).

| Bras | Balanced accuracy | 2020 | 2021 | Corrections / erreurs introduites | Borne inf. appariée 95 %, points vs TWIN |
|---|---:|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — | — |
| Socle statique | 49,094 % | 48,665 % | 49,326 % | 112 / 149 | −10,016 |
| Ordre réel, 1/3/6 h | 49,036 % | 47,435 % | 50,503 % | 117 / 157 | −10,207 |
| Paires permutées | 49,697 % | 49,936 % | 49,299 % | 117 / 149 | −9,750 |

Le signal d'ordre perd **7,281 points contre TWIN**, et **0,662 contre la permutation**. Le socle lui-même perd 7,223 points. Aucun gain ni promotion ; cette conclusion porte sur les trois retards préspécifiés et ces fenêtres, pas sur l'ensemble des dépendances temporelles intrajournalières. La permutation préserve le produit contemporain et les deux marges, mais élimine l'ordre. L'assertion de ces invariants, des fixtures de signes et des labels passe.

[Code](run.py), [métriques](metrics.json), deux exécutions identiques octet pour octet. Dépendances Python NumPy/pandas/SciPy/scikit-learn, lancement `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine> <trace-TWIN-npz>`. SHA-256 du code : `e9575aac9339585bb59a7aecabb17460fadb390777d19aec9c3dc6bad3927c80`, métriques : `2f38805bc5f01033ad1552114d52d7f090dcb33c2744c117405b0623e3ef137f`. La comparaison réutilise la trace TWIN existante ; ses prédictions individuelles ne sont pas publiées.
