# H+1 · Les corps des gros volumes ne battent pas les témoins

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Au sein de dix M5, signe du contraste entre les deux corps des plus gros et des plus petits volumes. **26 278 fenêtres TRAIN**, même correction du repère et repli pour tous les bras. Les rangs sont invariants quand on change l’unité de volume ; 4 et 5 dates seulement avec égalité à un bord du classement.

| BA par année d’origine | 2020, 8 760 heures | 2021, 8 759 heures |
|---|---:|---:|
| CUT local | 56,819 % | **53,813 %** |
| Rang de volume observé | 56,544 % | 53,201 % |
| Rang de volume décalé dans la même fenêtre | **56,909 %** | 53,686 % |
| Rang des amplitudes de corps | 56,358 % | 53,213 % |
| Signe de la somme des corps | 56,630 % | 53,335 % |

Le volume réattribué temporellement change le symbole face à l’original sur **4 946 et 4 998** fenêtres. L’original corrige 142/123 décisions et en dégrade 166/177 ; borne basse −0,488 / −0,945 point. En 2020, son Brier est un peu plus bas que CUT, mais la BA directionnelle baisse et le Brier se dégrade en 2021. Le léger +0,091 point du témoin décalé en 2020 a aussi une borne négative. Cette construction distingue la localisation de l’activité, sans signal stable sur la direction suivante.

Garde H+1 et empreintes d’entrée vérifiés. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas publié ni réserve.
