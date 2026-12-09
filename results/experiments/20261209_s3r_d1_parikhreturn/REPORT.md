# D1-799 · PARIKHRETURN

Le corps de chaque paquet de 15 minutes donne un signe. Le vote de ses petites bougies négociées peut donner un autre signe. On cherche la première égalité admissible des comptes des trois signes après divergence, là où l'ordre des deux suites reste différent. Le témoin sans contrainte d'ordre réussit 690 fermetures contre 688 avec cette contrainte : la condition d'ordre ne discrimine ici que peu. Le code préserve néanmoins le champ d'ordre pour les deux témoins ; c'est une ablation de la **règle de coupe**, pas du décodeur.

| Variante | Jours d'émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, retour typé par ordre | 688 | 53,622 % | 53,783 % |
| M5, même règle | 958 | 54,190 % | 54,122 % |
| M1, retour sans critère d'ordre | 690 | 53,504 % | 53,783 % |
| M1, coupe fixe 6 h | 1 826 | 53,647 % | 53,012 % |
| TWIN gelé | 1 826 | 54,521 % | 54,521 % |

Les 1 826 jours restent dans la cible ; repli sur TWIN sans fermeture. Avec TRAIN long, M1 change 47 décisions, delta −0,737 point, IC 95 % par mois [−1,480 ; +0,012] point, Brier 0,247777 contre 0,247736. Sur les 390 jours où tous les témoins ferment : M1 long 55,155 %, M5 long 54,865 %, TWIN 56,945 %. Sur tout le lot, les émissions M1 sont moins fréquentes (37,7 % contre 52,5 %) mais plus tôt en moyenne (123 contre 155 min). Les tendances M1/M5 ne s'interprètent pas hors support commun. Plus d'années double les jours TRAIN (711 à 1 441) mais les fermetures de la règle M1 montent de 191 à 348 seulement. Aucun gain robuste ni validation indépendante.

[Protocole avant exécution](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/parikhreturn_d1_799.py). Python 3.12.16/NumPy 2.3.5 ; deux sorties identiques à l'octet pour agrégats et archive individuelle privée. Fixtures de renversement, préfixe et témoin d'ordre. Depuis la racine avec le manifeste et les entrées épinglées :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/parikhreturn_d1_799.py /tmp/trame-parikhreturn
```
