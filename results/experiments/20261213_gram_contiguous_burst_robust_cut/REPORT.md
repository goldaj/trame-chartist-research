# GRAM · Couper après un sens qui survit à la perte d’un paquet contigu

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Règle de robustesse, 19 683 mots ternaires de 9 symboles | Coupe observée | Sans clôture |
|---|---:|---:|
| Supprimer un seul symbole | 12 968 | 6 715 |
| Supprimer jusqu’à un tiers, d’un seul tenant | **7 402** | **12 281** |
| Supprimer jusqu’à un tiers, où qu’ils soient | 5 550 | 14 133 |

La frontière contiguë diffère de la frontière unitaire dans **8 222** mots, et de la suppression arbitraire dans **2 326**. Ces différences comprennent les fermetures déplacées et les fins censurées. **Dix histogrammes identiques** incluent à la fois un mot accepté et un mot refusé à longueur neuf. Exemple : `− 0 0 0 + + 0 + +` résiste : le groupe contigu de longueur ≤3 enlève au plus deux unités positives, pour un net +3. `− 0 0 0 0 + + + +` échoue car un paquet de trois positifs laisse zéro. L’ordre intervient sans modifier les quantités ni l’échéance du test.

Calcul exact : multiplier les signes par le sens de la somme, calculer la meilleure somme d'un bloc de longueur autorisée, comparer strictement cette somme au net positif. Pour un sous-ensemble arbitraire, remplacer le meilleur bloc par les k plus grandes valeurs strictement positives : l’ordre s’efface. Accord exhaustif avec la suppression explicite, implications entre les trois règles et préfixes immuables par troncature vérifiés. Deux relectures `python run.py` identiques. Une disparition réelle ne doit pas être imputée ; une preuve synthétique de différence n'est ni un signal de marché ni une estimation de fréquence. Prochaine porte : support commun en données observées, front et durée appariés, plafond de corrections avant entraînement. Pas de prix ni de réserve.
