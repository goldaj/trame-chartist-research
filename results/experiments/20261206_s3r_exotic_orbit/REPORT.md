# Cycle 02 · ORBIT : quatre rangs à 54,28 % sur BTC H1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/92e504a6084304bca153fb81cb56465bc66140af/research/s3r_exotic/PROTOCOL_02_ORBIT.md). Même série et même cohorte horaire causale que DR8 : 60 779 origines TRAIN avant 2020, 17 520 MONITOR 2020–21. Toutes les valeurs ci-dessous sont exploratoires.

| Variante | Score équilibré | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Signe courant | 53,18 % | 0,249103 |
| Signe du dernier choc | 53,35 % | 0,249085 |
| Ridge20 rendements | 53,13 % | 0,249231 |
| ORBIT, 4 rangs | **54,28 %** | **0,247525** |
| ORBIT, 16 champs | 54,18 % | 0,247992 |
| ORBIT, 64 champs | 53,95 % | 0,248185 |
| ORBIT, 208 champs (bras principal préspécifié) | 53,89 % | 0,248496 |
| 208 colonnes par répétition de quatre rangs | 54,16 % | 0,247875 |
| ORBIT 64, ordre des rendements inversé | 49,93 % | 0,250081 |

Le bras principal bat Ridge20 de 0,76 point, IC apparié mensuel [0,26 ; 1,25], mais pas le contrôle répété (−0,26 point, IC [−0,69 ; +0,17]). Le gain dépasse moins d'un point sur Ridge pour ce bras et le critère de promotion ne passe pas. Le meilleur bras descriptif, 4 rangs, fait +1,15 point vs Ridge, sans être le bras principal. C'est une référence compacte à garder, pas un candidat validé. La répétition sous pénalité Ridge change aussi la régularisation effective; elle ne prouve pas une nouvelle information. L'inversion modifie l'orientation temporelle et le rôle du dernier point : diagnostic, pas null statistique. Les champs sont colonnes nominales et le Ridge a un intercept ajouté ; des colonnes sont constantes ou dupliquées et ne se comptent pas comme autant de signaux indépendants.

Contrats : ordre d’un chemin monotone, chemin plat, invariance à une échelle positive, sous-blocs imbriqués. Exécuté et rejoué avec Python 3.12.16 et NumPy 2.3.5; agrégats et archive privée identiques octet pour octet. Données et prédictions par cas non publiées; empreintes dans [metrics.json](metrics.json). Reproduction : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.orbit --out exotic02` depuis la racine avec le [corpus H1 épinglé](../../../research/s3r_btc/README.md) dans `input/`. Aucun calcul de cibles après 2021.

**Suite** : grammaire des bassins et persistances. Comparer à ORBIT-4 à largeur active fixe, puis élargir. Pour l'indépendance, aucun usage des jeux réservés à ce stade. Ne pas comparer directement au R-G1 historique sans le réévaluer sur cette cohorte.
