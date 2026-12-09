# D1-813 · ENVELOPESHEAR

**Supprimer simultanément des sommets des enveloppes haute et basse ne bat pas TWIN.** Une nouvelle bougie peut changer à la fois la pente de l’enveloppe des plus hauts et celle des plus bas. Le token ferme quand deux sommets au moins disparaissent de chaque côté, en nombre identique. Un sommet est une bougie horodatée à la clôture, pas un instant estimé de transaction.

| Variante | Jours d’émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, même nombre des deux côtés | 1 816 | 53,300 % | 53,639 % |
| M5, même définition | 760 | 53,868 % | 53,766 % |
| M1, nombres potentiellement différents | 1 823 | 53,868 % | 53,893 % |
| M1, les deux enveloppes uniquement sur les clôtures | 1 172 | 54,555 % | 53,563 % |
| TWIN gelé | repli, 1 826 jours | 54,521 % | 54,521 % |

Le protocole prévoyait qu’une source de clôture commune ne puisse pas émettre ; c’était faux. Le contre-exemple synthétique des niveaux `(-2,-8,-7,-4,-5,-5)` a été reproduit avec le code et une vérification indépendante des pentes : au sixième point, deux sommets sont retirés de chaque enveloppe. Les deux chaînes n’ont pas les mêmes prédécesseurs. Le témoin reste pertinent pour isoler l’apport des hauts et des bas, mais n’est pas nul par construction. Sa petite hausse nominale en TRAIN court ne valide pas le candidat.

Sur l’ensemble, M1 long change 93 décisions, delta −0,882 point (IC95 % par mois [−1,803 ; +0,107]), Brier 0,247773 contre 0,247736. Sur les **756** jours où les deux résolutions ferment, M1 long 55,304 %, M5 long 54,542 %, TWIN 56,226 %. Remonter plus loin augmente les exemples TRAIN de 638 à 1 240, sans dépasser la référence.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/envelopeshear_d1_813.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures de suppression et de suffixe. Données individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/envelopeshear_d1_813.py /tmp/trame-envelopeshear
```
