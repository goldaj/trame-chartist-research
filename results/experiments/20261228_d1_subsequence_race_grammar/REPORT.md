# Course causale de sous-suites monotones J+1

42 ajustements, 256 fixtures à huit pas, deux replays JS identiques. CSV D1 Bitstamp 2012–21, empreinte vérifiée, fenêtre de neuf clôtures déjà closes ; [protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

| DEV | Jours | Non fermés | LAST | BAG | RACE | TIME | JOINT | REV | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 2 | 44,059 | 56,571 | 49,124 | 48,747 | 46,651 | 51,901 | 54,514 |
| 2016 | 366 | 1 | 53,068 | 55,256 | 53,764 | 48,727 | 52,125 | 49,460 | 51,667 |
| 2017 | 365 | 2 | 46,597 | 49,180 | 52,407 | 50,240 | 49,687 | 53,539 | 53,880 |
| 2018 | 365 | 0 | 55,632 | 50,620 | 48,464 | 49,775 | 46,498 | 52,137 | 51,047 |
| 2019 | 365 | 0 | 51,005 | 50,506 | 51,342 | 48,081 | 53,384 | 50,956 | 53,265 |
| 2020–21 | 731 | 1 | 57,362 | 53,069 | 52,688 | 52,033 | 52,094 | 49,854 | 49,637 |

La fermeture JOINT diffère du témoin d'ordre sur 628/731 origines récentes et du retard sur 560/731. Il y a seulement une fenêtre sans fermeture sur 731, mais cette forte densité n'améliore pas la direction. JOINT 52,094 % vs LAST57,362 %, 164 réparations et 195 dégradations, borne −9,587 points. RACE 52,688, TIME52,033. TIME améliore légèrement NLL (0,689653 vs 0,690935) sans gain directionnel. Pas de transport ; en 2019 JOINT53,384 contre LAST51,005, borne−2,636 points et retard très proche. 

## Diagnostic structurel après fixtures : BOTH est impossible à la première fermeture

Supposons que deux sous-suites strictes croissante et décroissante de longueur 4 soient achevées simultanément pour la première fois au point x. Elles ont chacune une sous-suite précédente de longueur 3, avec dernier point a<x pour l'une, b>x pour l'autre. Leurs dates diffèrent car a<b. Si a est antérieur à b, la sous-suite croissante aurait pu finir déjà en b, puisque b>x>a. Sinon la sous-suite décroissante aurait pu finir déjà en a. Contradiction. Le même raisonnement vaut pour tout seuil commun de longueur >=2. Le résultat ne dépend pas du nombre de niveaux ou des égalités.

Les 256 fixtures contiennent bien 13 états de course et durée (aucune fermeture, ou deux signes × six durées), aucun BOTH. Les bornes de temps résultent d'un premier préfixe de longueur 4 au plus tôt, 9 au plus tard. Le prior nominal JOINT sur 56 cellules (incluant LAST) comporte donc au moins 30 cellules impossibles avant autres contraintes de signe. Diagnostic découvert après préengagement, modèle laissé tel quel ; ne pas retuner sur le lot.

Limites : fenêtre roulante distincte d'un parseur global disjoint, pas de TWIN apparié, DEV déjà réutilisés ; aucune donnée brute, poids ni prévision individuelle publiée. Réserve fermée ; aucune promotion.
