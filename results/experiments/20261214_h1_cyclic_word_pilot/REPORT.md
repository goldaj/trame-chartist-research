# Rotation entre deux mots H+1 : pas de gain

Sur 8 757 origines pré-2022, CUT obtient **53,814 %** de précision équilibrée. La rotation non triviale active 231 origines (2,64 %), toutes avec vote : **53,724 %**, 65 réparations contre 73 erreurs induites. IC95 % apparié du différentiel par jours UTC [−0,365 ; +0,197] points. Sur la même activation la dernière tranche seule obtient 53,804 %, 67 réparations et 68 erreurs induites. L'histogramme seul active 737 origines (53,543 %) ; la variante inversée 254 (53,598 %). Ces deux différences de couverture ne permettent pas une attribution causale à l'ordre. L'oracle de la seule activation rotation, avec repli CUT ailleurs, plafonne à 55,957 % sur 43 800 origines.

Vérifications exécutées : fixture rotation non triviale/identité, invariance du préfixe, empreintes des données et garde de l'horloge UTC ; le miroir est un témoin empirique, non une nouvelle preuve synthétique. Pas d'ajustement, ni accès 2022–26 ni diffusion de données par cas. Ce vote est écarté ; ne pas réutiliser 2021 pour en régler les seuils. La propriété syntaxique testée ne valide pas la prévision.

Reproduction avec NumPy : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python h1_cyclic_word_pilot.py INPUT_MINUTE_2021.csv.gz CUT_ARCHIVE.npz` (fichiers dont les SHA256 sont vérifiés par le code).
