# VALID · Les signatures voisines ne suffisent pas à choisir à J+1

Protocole préalable f5877e34094d99dbee4621077087c90a18191655. 730 jours TRAIN 2017–18, 1 095 MONITOR 2019–21 avec 1 030 désaccords, 935 signatures inédites. Remplacement autorisé chaque jour. Aucun accès à la réserve ni sélection des tailles par score.

| Distance | Routeur 31 voisins | Routeur 9 voisins |
|---|---:|---:|
| Nombre de dissidents | 53,862 % | 52,679 % |
| Hamming sur 209 votes | 51,144 % | 53,325 % |
| Jaccard sur 209 votes | 50,781 % | 53,547 % |

TWIN **55,062 %**, choix libre après coup **97,686 %**. Le bras 31 voisins par nombre retourne 353 fois sa décision, 170 améliorations et 183 dégradations ; son oracle sur ces seuls jours atteindrait 70,535 %. Le bras à la meilleure AUC, Jaccard à 9 voisins (0,528), ne bat pas le témoin. Point important : même lorsque la distance de Hamming au 31e voisin n'est que de 9 votes sur 209, la distance médiane de Jaccard est 0,833 ; la plupart des accords portent sur des experts qui ne veulent changer aucune décision. Les témoins stratifiés et leurs effectifs sont dans le JSON. Aucun gain directionnel ; davantage de voisins ou une distance plus précise n’ont pas rendu ce signal transférable. Pour la suite, isoler une information externe qui explique les régimes de fiabilité plutôt que refaire une recherche de seuil sur ces jours.
