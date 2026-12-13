# VALID · CUT ne couvre pas uniformément la grille 2017–21

La grille native CUT a **43 800 origines** et un seul saut de 25 h. Les 24 clôtures absentes sont du **25 avril 2020 à 22 h** au **26 avril à 21 h UTC**, incluses. Les origines des horizons correspondants occupent [25 avril 21 h, 26 avril 21 h). Le jour bissextile du 29 février est bien présent ; la différence avec la grille régulière ne vient pas du calendrier. TWIN a ses 1 826 minuits UTC jusqu'au 31 décembre 2021.

L'archive M1 Bitstamp vérifiée contient **1 440 minutes uniques sur 1 440** dans chacun des trois blocs successifs autour de l’écart. Dans le bloc des origines écartées, **1 162** ont un volume positif (contre 1 272 avant et 1 435 après). C'est incompatible avec l'idée que les minutes manquent dans **ce fichier**, mais pas une preuve de l'origine de l'écart, de sa disponibilité historique en temps réel ou du comportement de la source horaire initiale. À reconstituer séparément dans le producteur de CUT si on veut un nouveau repère ; ne pas combler silencieusement les labels ni traiter l'absence comme un marché plat. Les contrôles Livre beige utilisent déjà les origines réellement présentes.

Double replay identique, empreintes des trois sources contrôlées, aucun cours, label ou prévision exposé, réserve fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).
