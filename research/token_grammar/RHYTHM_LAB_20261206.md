# Laboratoire des rythmes — 6 décembre 2026

Jason propose de s'inspirer de la musique, sans interrompre les autres pistes. Le tempo est une analogie de représentation : des variations de prix ne sont ni des notes ni une preuve de périodicité. Ces hypothèses doivent être testées sur les mêmes cibles et face aux mêmes repères, sans ouvrir de réserve.

| Piste | Ce que le token lirait | Témoin et risque |
|---|---|---|
| **D1 · EUCLIDRHYTHM — répartition des accents** | Dans les 24 dernières heures, relever les 6 et les 9 plus grandes variations absolues : ce sont les accents. Mesurer à quel point leurs espacements ressemblent à deux motifs répartissant régulièrement ces accents dans la journée, puis encoder le sens porté par les accents qui tombent au bon endroit. Faire la différence entre motif ancré au début du jour et meilleur décalage d'un même motif. | Garder les mêmes mouvements, transposer la mesure ou utiliser une grille irrégulière avec le même nombre de pulsations. Risque : confondre régularité des mouvements et artefact de l'heure UTC. |
| **H1 · SYNCOPATION — fort mouvement hors du temps fort** | À chaque prévision, relire les 12 ou 16 dernières heures comme une grille à temps forts. Un accent faible dans la grille mais réel dans les retours ne compte comme syncope que s'il précède un emplacement métriquement plus fort où l'accent réel manque. Encoder fréquence, sens et position (fin ou début). | Garder les impulsions et les signes, tourner la grille d'un cran ou déplacer les contrastes circulairement. Le bispectre H1-147 testait des phases stationnaires et était invariant à la rotation ; ici on teste précisément l'alignement et la succession. |
| **H1/D1 · POLYRHYTHME — plusieurs couches** | Prendre deux suites d'événements qui ne se définissent pas de la même façon : prix (direction et amplitude) et activité (volume réellement observé, ou nombre de transactions si disponible à la même cadence). Chercher l'avance et le retard d'un motif de pulsations d'une couche par rapport à l'autre. | Décaler le volume ou le nombre sans modifier ses marges et tenir la même couverture de dates. Les changements de place et d'unité peuvent imiter un tempo ; commencer sur une seule place et vérifier ensuite. |
| **D1 · SILENCES ET PHRASÉS** | Encoder les longueurs de silences relatifs entre chocs et la phase à laquelle chaque motif se termine. Un motif peut mélanger quelques chocs forts et des plages de quasi-immobilité. | Même distribution des intensités et des durées en échangeant l'ordre. Ne pas répéter STREAK, COMPRESS ou PATHMEMORY sous un autre nom : isoler le tempo et pas seulement les chaînes de signes. |

Ordre proposé : un pilote D1 sur les espacements et un pilote H1 sur les syncopes, chacun préenregistré. Pour toute figure, commencer par deux suites synthétiques de mêmes retours comme multiensemble, dont une sonne sur les temps forts et l'autre à contretemps. Un token qui les distingue a réussi un test de représentation, pas un test de prévision. Rapporter la part des changements, la précision équilibrée et le Brier, puis changer de famille si le motif n'apporte rien. [Atlas général](EXOTIC_ATLAS_20261206.md).

## Pilotes achevés

- [H1 · SYNCOPATION](../../results/experiments/20261206_s3r_exotic_syncopation/REPORT.md) : 55,67 % vs CUT 55,71 % ; décaler les impulsions donne 55,73 %, témoin non promu.
- [D1 · EUCLIDRHYTHM](../../results/experiments/20261206_s3r_d1_euclidrhythm/REPORT.md) : 53,96 % vs TWIN 54,52 % ; grille irrégulière 53,93 %.

Les deux fixtures distinguent une phrase de sa transposition. Aucun gain directionnel robuste. Tester séparément, si pertinent, des rythmes superposés issus d'entrées distinctes ; continuer les autres familles sans attendre.

- [H1 · POLYRHYTHM](../../results/experiments/20261206_s3r_exotic_polyrhythm/REPORT.md) : 55,65 % vs CUT 55,71 %. L'avance des accents de volume est descriptive seulement, pas un gain sur la cible H1. Changer de famille avant une éventuelle nouvelle mise à l'épreuve du rythme.

- [H1 · OMISSION](../../results/experiments/20261206_s3r_exotic_omission/REPORT.md) : l'âge du dernier accent améliore le Brier de prévision de l'activité (−7,47 % contre horloge seule), mais pas la direction du BTC (55,67 % vs CUT 55,71 %). Test distinct des temps forts fixés et des silences plats.

- [D1 · SILENTDAY](../../results/experiments/20261206_s3r_d1_silentday/REPORT.md) : le retard depuis le dernier accent améliore le Brier de volume (−12,7 % contre horloge seule), mais pas la direction du jour suivant (53,80 % vs 54,52 %). Aucune journée à au moins 50 % de probabilité d'impulsion estimée.
