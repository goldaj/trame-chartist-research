# H+1 : l’orientation d’une boucle prix/volume ne bat pas CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py). 17 352 heures TRAIN, **26 279 heures MONITOR** 2019–2021. L'orientation distingue deux parcours de mêmes gestes mais d'ordre inversé. 596 émissions négatives, 437 positives, 8 501 rétrogradations d'aire nulle, 16 745 origines sans clôture. Les fixtures vérifient le trou, les préfixes, l'ordre et le recalcul des cibles ; l'inversion des étiquettes du suivi ne change pas les probabilités apprises.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | 55,964 % | 0,245204 | – |
| Correction constante | 55,702 % | 0,245297 | 601 / 642 |
| Fermeture sans orientation | 55,545 % | 0,245309 | 807 / 903 |
| Orientation | 55,609 % | 0,245338 | 902 / 985 |
| Orientation retardée d'une heure | 55,672 % | 0,245431 | 762 / 808 |

Orientation −0,355 point vs CUT ; IC mensuel de la différence [−0,638 ; −0,072] point. Ni signal de dépassement, ni raison de privilégier le token orienté. Rejeu depuis le checkout TRAME avec `PYTHONPATH=. python results/experiments/20261212_h1_loop_erased_orientation/check.py` ; empreintes BTC H1 et CUT dans le code. Configuration CPU mono-fil, réserve 2022–26 intacte, aucun prix ou choix par origine publié et aucune opération de trading.
