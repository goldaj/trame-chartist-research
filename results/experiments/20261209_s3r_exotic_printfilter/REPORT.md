# H1-816 PRINTFILTER · Remonter jusqu’en 2012 sans compter les minutes vides
 
Durée nécessaire pour obtenir **32 minutes avec volume positif** : médiane de **300 minutes en 2012**, contre **31 en 2017–21** (durée jusqu’à la plus ancienne clôture). Avec un plafond de huit heures et une intersection commune à toutes les variantes, **2 548 origines de 2012** sont utilisables sur 8 783, soit **29,0 %**. TRAIN passe de **34 641 à 37 189 heures** (+7,4 %), sans changer les 43 800 origines de test.
 
| Lecture | TRAIN 2013–16 | TRAIN 2012–16 |
|---|---:|---:|
| Horloge des minutes avec volume | 55,712 % | 55,638 % |
| Horloge ordinaire | 55,693 % | 55,624 % |
| Masque d’activité retardé | 55,701 % | 55,627 % |
| CUT, même cohorte | 55,714 % | 55,714 % |
 
Ajouter 2012 donne **−0,075 point** sur la grammaire active (IC95 % par mois **−0,164 à +0,019**). Le léger avantage de lecture active sur la lecture ordinaire avec TRAIN long (+0,014 point) n’est pas établi. Le gain de couverture et la durée de lecture sont réels ; leur utilité prédictive n’est pas démontrée. La source ne dit pas si chaque zéro correspond à l’absence réelle de transactions ou au mode de remplissage : on exploite strictement le volume fourni. Variante d’horloge, non comptée comme nouvelle famille au registre strict pour l’instant.
 
Les origines 2017–21 restent uniquement exploratoires, réserve 2022–26 fermée. PAXG avant son existence non construit, aucun ordre. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/printfilter_h1_816.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/printfilter_h1_816.py print816/a`.
