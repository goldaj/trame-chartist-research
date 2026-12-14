# J+1 — Garder TWIN hors du séjour réduit la perte, sans créer de gain

Mêmes 362 jours 2021. TWIN local **55,853 %**. La tête autonome « série terminale hors plage » donnait 52,623 %. En conservant TWIN sauf quand la série terminale comporte au moins trois tranches closes, on remonte à **54,223 %**, exactement comme avec le **dernier signe seul sur le même masque** (14 corrections, 20 erreurs nouvelles dans les deux cas). Le témoin occupation nette fait 54,213 % (15/21).

Le masque couvre 130 jours, mais la tête ne change que 34 décisions. Le masque relâché à toute série non nulle couvre 175 jours et ramène la tête à 53,090 %, soit 17/27. L’IC95 descriptif du primaire contre TWIN [−4,867 ; +1,662] points ne soutient pas une promotion. Le Brier nominal du candidat masqué (0,248593) est moins bon que celui du dernier signe masqué (0,248327) et de l’occupation masquée (0,248170), et ne change pas la conclusion directionnelle.

Contrôle fixé avant exécution, paramètres ajustés sur 2016 seulement et inchangés depuis le pilote, cibles communes vérifiées et UTC testé. Aucun prix ou résultat par cas publié. Gel `18222fc822d1640885d27865cb8aec1c8c9d4108`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy, scikit-learn).
