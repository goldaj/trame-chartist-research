# H1-174 · COUNTERMOVE

Sur 43 800 origines, **55,692 %** pour les excursions adverses, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,153 ; 0,110] point). Nombre d'années devant CUT : 2 ; 674 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Excursions et temps sous repère | 55,692 % | 0,245615 |
| Retours inversés dans chaque bloc | 55,596 % | 0,245609 |
| Étendue et directions locales | 55,449 % | 0,245530 |

Le recul maximal est le plus grand opposé d'une somme négative contiguë : retourner les rendements préserve l'ensemble de ces sommes. Le témoin inversé conserve donc mathématiquement ce champ, pas nécessairement le temps passé sous le point de départ. Le comparatif à étendue conserve un contrôle distinct. Vérification après exécution : écart maximal des deux champs de recul 2,22 × 10⁻¹⁶ (arrondi numérique), aucune différence au-delà de 10⁻¹². Les drapeaux stricts dans les agrégats comptent ces arrondis ; à cette tolérance, le temps sous le départ change sur 37 752 et 37 750 origines. Le candidat bat chacun des deux témoins (bornes corrigées positives) mais pas CUT. Fixtures de chemins différents à cumul et amplitude égaux, prix plat, échelle et mutation future. CUT et replay bit à bit. Aucun détail individuel publié, aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_174_COUNTERMOVE.md) · [Code](../../../research/s3r_exotic/countermove.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.countermove --manifest input-manifest.json --out exotic174`. Reconstituer auparavant CUT H1-54.
