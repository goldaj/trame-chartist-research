# H1-782 · TICTRANSPORT

Sur **30 autres annonces** (sans chevauchement avec les dates de H1-778), les coefficients d'origine n'ont pas été réappris. La composition et le net relatif seul prennent **exactement les mêmes décisions**, y compris avec une heure de retard. Les deux corrections supplémentaires du pilote initial ne se reproduisent pas. Aucun modèle n'est promu.

| Variante | Première heure stricte | Une heure plus tard | Global nominal (43 800 origines) |
|---|---:|---:|---:|
| CUT | 42,76 % | 50,00 % | 55,714 % |
| Net relatif | 49,55 % | 50,00 % | 55,719 % |
| Net et compensation sans identité | 49,55 % | 50,00 % | 55,719 % |
| Net/100 Md$ borné | 45,70 % | 46,67 % | 55,716 % |
| Composition complète | 49,55 % | 50,00 % | 55,719 % |

À la première heure, composition contre CUT **deux corrections, aucune dégradation**, +6,79 points sur 30 heures, IC trimestriel [0 ; +16,23], et **+0,0046 point global**, borne corrigée nulle. À +1 h, deux corrections et deux dégradations ; l'équivalence avec le net seul laisse seulement une différence de probabilités. Brier nominal 0,256444 contre 0,257120 net relatif et 0,262965 CUT, mais au décalage 0,245981 contre 0,245922 du témoin sans identité. Cela ne confirme ni l'intérêt du typage pour la direction, ni un gain sur un lot indépendant prospectif.

Le [lot](corpus.json) contient 12 annonces 2018, 12 de 2019, six de 2020 absentes du pilote, heures nominales vérifiées et contrôlées à +1 h, sans nouvelle publication de révisions comme entrées. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/tictransport_h1.py) · [Métriques et sceau](metrics.json). Deux lectures identiques avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.tictransport_h1 exotic782/a exotic778/a/selection.json`, puis `b` pour les chemins ; le [pilote](../20261209_s3r_exotic_ticrelease/REPORT.md) permet de reproduire le sceau privé. 1,11 et 1,04 s, réserve fermée.
