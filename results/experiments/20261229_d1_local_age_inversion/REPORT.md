# J+1 · L'inversion de mémoire est observable, mais ne transporte pas un gain

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement `fd1d6e012c2d57ac5d2aab38bda45bb0cbbf512d`, contrôle empreinte, 1 298 fixtures dont le contre-exemple à trois instants, 116 préfixes, deux replays CPU identiques. Six fenêtres exploratoires et mêmes cibles ; 60 scores et 12 diagnostics oracle. 

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 | R / D 2020–21 | Borne vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 | 0 / 0 | 0,000 |
| COUNT | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | 99 / 133 | -7,871 |
| LAST-REL | 48,562 | 47,921 | 51,316 | 50,324 | 48,960 | 50,213 | 182 / 227 | -12,242 |
| LAST-INVERSION | 45,255 | 47,592 | 51,361 | 50,195 | 49,384 | 54,396 | 22 / 46 | -4,833 |
| LAST-RESET-REL | 45,905 | 49,002 | 49,591 | 49,091 | 47,564 | 53,841 | 92 / 121 | -7,487 |
| LAST-LOCAL-AGE | 46,819 | 49,780 | 46,351 | 48,642 | 46,769 | 48,610 | 148 / 204 | -13,224 |
| LAST-JOINT-AGE | 52,900 | 46,886 | 50,588 | 54,277 | 49,527 | 51,353 | 126 / 175 | -9,722 |
| LAST-REL-ROT | 48,944 | 46,731 | 53,003 | 45,550 | 52,449 | 52,187 | 144 / 185 | -9,460 |
| LAST-REL-LAG | 50,924 | 45,440 | 55,508 | 50,114 | 47,943 | 46,656 | 207 / 285 | -16,465 |
| LAST-INVERSION-ROT | 45,156 | 46,777 | 50,408 | 55,632 | 48,231 | 57,880 | 16 / 15 | -1,147 |

| Fenêtre | Origines | Inversion réelle / rotation | Codes inversion changés | Oracle masque réel / rotation |
|---|---:|---:|---:|---:|
| 2015 | 365 | 43 / 72 | 101 | 51,471 / 56,756 |
| 2016 | 366 | 57 / 54 | 98 | 56,026 / 54,826 |
| 2017 | 365 | 71 / 71 | 122 | 61,482 / 61,374 |
| 2018 | 365 | 63 / 67 | 114 | 63,543 / 65,156 |
| 2019 | 365 | 43 / 57 | 96 | 55,028 / 55,809 |
| 2020–21 | 731 | 101 / 143 | 218 | 62,654 / 65,816 |

Le primaire récent atteint 50,213 contre 57,362 pour LAST, 182 réparations et 227 dégradations ; borne -12,242 pp. Il perd aussi face à ROT (borne -4,444 pp) et ne se distingue pas du LAG avec borne positive. Les 101 inversions réelles sur 731 jours sont moins nombreuses que les 143 du contrôle ; la rotation modifie 218 codes. L'oracle parfait dans le masque atteint 62,654 %, inférieur au contrôle 65,816 % : budget d'erreurs accessible distinct, ne pas inférer de signal. LAST-INVERSION ne fait que 54,396 (22R46D) ; il n'est pas un routeur explicitement limité au masque (dans certaines fenêtres le code non-inversé peut changer la décision de LAST), l'oracle n'est donc pas le plafond de ce décodeur complet. Dans la dernière fenêtre, ses 68 bascules sont toutes dans le masque. LAST-INVERSION-ROT affiche 57,880 %, +0,518 pp descriptif et borne −1,147 ; aucun gain établi. LAST est un témoin local, le score gelé TWIN 56,317 % n'est pas une comparaison appariée. Le résultat confirme qu'un reset plus fréquent ne garantit pas âge plus court, mais ne valide ni une orientation ni un prédicteur. Pas de promotion ni réoptimisation ; réserve fermée.
