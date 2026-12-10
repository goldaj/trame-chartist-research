# VALID — plafond du désaccord partiel des voix

Test sans nouvel entraînement, sur les mêmes origines historiques que H1-1026 et D1-929. On suppose qu'un routeur laisse la référence intacte hors des clôtures de rang un et corrige **toutes** ses erreurs sur ces clôtures. Le calcul pondère les deux directions à parts égales.

| Horizon | Clôtures | Erreurs de référence dans le masque | Référence | Plafond avec l'étiquette future | Prédictions réellement modifiées dans le masque |
|---|---:|---:|---:|---:|---:|
| H+1 | 11 063 / 43 800 | 4 874 | 55,714 % | 66,840 % | 114 |
| J+1 | 466 / 1 826 | 216 | 54,521 % | 66,208 % | 53 |

Le plafond reste supérieur à 60 % dans chaque année (minimum 65,906 % H+1 et 62,042 % J+1). Contrairement aux pavages stricts, la seule couverture n'exclut donc pas mathématiquement les 60 %. Elle ne démontre aucun signal : le routeur parfait connaît les réponses à l'avance, et l'expérience réelle dégrade les deux références. On ne promeut pas le candidat. Une prochaine intervention devra détecter des erreurs à partir d'informations causales et se comparer à un masque de même taille, pas seulement montrer qu'elle couvre des cas.

Précontrôle UTC réussi ; deux exécutions identiques ; réserve 2022–26 fermée. Comparatif exploratoire, aucun fit ajouté. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_shear_ceiling.py` avec les deux sorties privées déjà reproduites. La première invocation a échoué avant lecture des résultats, sur le nom de la constante de délai quotidien ; constante corrigée et empreinte recalculée avant calcul. Aucune prédiction individuelle publiée.
