# Un score honnête pour les blocs monde à événements rares

Protocole avant calcul b84e2320abeec81b32981fe0ea698d65d52c6e03. 130 321 identités numériques (erreur max 1,78e−15) et 7623 comparaisons du score pondéré. Deux replays identiques, aucun prix, événement réel ou ajustement.

## Identité
Pour E=nouvelle édition et C=contenu sous E, q(E,C)=q(E)q(C|E), donc la perte logarithmique par origine vaut L(E)+1_E L(C|E). L'espérance est CE(p_E,q_E)+p_E CE(p_C,q_C). Un modèle qui prévoit bien la persistance peut avoir un score joint acceptable tout en ne sachant rien du nouveau contenu. Il faut publier rappel/précision d'événement et log-loss d'état, log-loss conditionnelle du contenu sur les vraies annonces et log-loss joint. Cette mesure conditionnelle évalue une prévision de contenu faite *avant* annonce, pas une prévision révisée avec E connu.

## Pondérer une perte n'est pas conserver une probabilité
Si coût de l'événement réel w fois plus grand, R(q)=−(1−p)log(1−q)−wp log q. R'(q)=(1−p)/(1−q)−wp/q (en unités log naturel ; constante positive pour bits). R''>0 et minimiseur q*=wp/(1−p+wp), qui n'est p que si w=1 ou p aux bornes. 594 couples (p,w>1) ont un optimum strictement différent du vrai p sur la grille. Ne pas traiter q* comme une probabilité calibrée ; si une décision a un coût asymétrique, séparer estimation et décision.

## Exemple synthétique
Événement réel 1 % des origines, contenu conditionnel A70 % : la modalité la plus probable est toujours l'absence. Les cinq modèles ont tous top1 99 %, même celui qui gonfle l'occurrence à 50,251 % en optimisant la perte pondérée par 100. Leur perte jointe diffère fortement : vérité 0,089606 bit/origine, contenu uniforme 0,090793, poids évènement 1,015936. La qualité de contenu est bien distincte (0,881291 vs 1 bit par nouvelle édition). Une précision top1 élevée et l'usage de poids de classes ne règlent pas l'objectif de token monde.

Ce sont des exemples synthétiques, pas résultats de TRAME ou d'annonces particulières ; ne pas promouvoir de modèle. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
