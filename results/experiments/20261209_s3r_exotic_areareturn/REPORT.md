# H1-900 · AREARETURN

Un token se ferme à la première boucle du couple corps/mèche qui revient à l’origine en entourant une surface. Un même multiensemble d’impulsions peut dessiner un carré ou se défaire en deux allers-retours : le carré ferme, les allers-retours non. Le calcul en ligne égale un rejeu impératif sur 100 mots synthétiques et la première coupure ne bouge pas à l’ajout d’un pas futur.

| Découpage | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, retour avec aire | 7 031 (16,05 %) | 55,735 % | 55,729 % |
| M5, retour avec aire | 2 271 (5,18 %) | 55,713 % | 55,695 % |
| M1, même coupe mais aire omise du token | 7 031 | 55,719 % | 55,738 % |
| M1, premier retour simple (témoin de coupe) | 10 274 (23,46 %) | 55,711 % | 55,731 % |
| CUT gelé, mêmes origines | — | 55,714 % | 55,714 % |

43 800 origines communes. La fermeture médiane est à 11 min en M1, 25 min en M5 ; 385 fenêtres conjointes. Le TRAIN long ajoute 1 611 fermetures M1 (1 799 → 3 410), sans améliorer son score contre TRAIN court. L’écart principal par rapport à CUT est **+0,014 point** (IC95 % par mois **[−0,022 ; +0,052]**), 80 décisions distinctes et Brier 0,245642 dans les deux cas. Retirer la valeur de l’aire ou accepter les simples retours ne dégrade pas clairement le score ; ce test ne valide donc ni le filtre géométrique ni l’encodage explicite de l’aire. Aucune nouvelle référence, aucune réserve ouverte.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/areareturn_h1_900.py) · [Métriques et empreintes](metrics.json). Deux relectures concordantes (métriques et archive privée comparées octet pour octet). Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/areareturn_h1_900.py /tmp/trame-areareturn
```
