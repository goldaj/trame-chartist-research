# Relecture étendue 011 — rangs 201–220

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports historiques intégralement lus, SHA conformes. SHEAF/SPRING/SUTURE rattachés au panel antérieur DR8/ORBIT tel que décrit ; aucune valeur de marché rééditée, aucune nouvelle collecte ou simulation, réserve intacte.

- 201. [20261206_s3r_exotic_session](../../../results/experiments/20261206_s3r_exotic_session/REPORT.md) : Fuseau civil New York bat UTC−5 mais pas créneau local décalé ni CUT ; calendrier théorique ≠ présence réelle.
- 202. [20261206_s3r_exotic_settlement](../../../results/experiments/20261206_s3r_exotic_settlement/REPORT.md) : Taux de financement réglés (dérivé) vs direction spot, couverture partielle, résidu causal avec marge de publication et témoin retardé ; pas gain.
- 203. [20261206_s3r_exotic_shadowbridge](../../../results/experiments/20261206_s3r_exotic_shadowbridge/REPORT.md) : Visibilité inclinée invariante à tendance affine, ponts horizontaux donnent autre description, mais presque aucun effet sur la décision.
- 204. [20261206_s3r_exotic_shadowmass](../../../results/experiments/20261206_s3r_exotic_shadowmass/REPORT.md) : Mèches minute pondérées par volume, témoins unitaires/désalignés concurrents, pas gain attribué.
- 205. [20261206_s3r_exotic_sheaf](../../../results/experiments/20261206_s3r_exotic_sheaf/REPORT.md) : MLP petit/grand à entrées nominales égales et graines/lots appariés ; étendre paramètres ne démontre ni gain de représentation ni puissance.
- 206. [20261206_s3r_exotic_shoal](../../../results/experiments/20261206_s3r_exotic_shoal/REPORT.md) : Excursions autour du centre des premières minutes, préfixe retourné avec histogramme et terminal identiques ; pas gain de segmentation.
- 207. [20261206_s3r_exotic_sieve](../../../results/experiments/20261206_s3r_exotic_sieve/REPORT.md) : Tamis morphologique bat lissage mais le résidu moyen linéaire est structurellement nul (somme conservée) sur une échelle ; témoin dégénéré.
- 208. [20261206_s3r_exotic_silence](../../../results/experiments/20261206_s3r_exotic_silence/REPORT.md) : Ordre des minutes plates bat permutation, mais pas simple activité ni CUT. Retirer ordre peut faire perdre sans que l'ordre soit utile.
- 209. [20261206_s3r_exotic_sluice](../../../results/experiments/20261206_s3r_exotic_sluice/REPORT.md) : Premiers franchissements des niveaux de l'heure antérieure, témoin ordre canonique et comptes mêmes, pas effet attribué.
- 210. [20261206_s3r_exotic_spine](../../../results/experiments/20261206_s3r_exotic_spine/REPORT.md) : Ablation RIFT à 11 sous-ensembles et correction 22 comparaisons ; 3 rangs intéressants, non-infériorité non établie.
- 211. [20261206_s3r_exotic_splice](../../../results/experiments/20261206_s3r_exotic_splice/REPORT.md) : Fusion rangs PIVOT/écarts terminal SEAM comparée aux familles et copies (pénalité Ridge différente), pas complémentarité démontrée.
- 212. [20261206_s3r_exotic_spring](../../../results/experiments/20261206_s3r_exotic_spring/REPORT.md) : Rejet de bornes/mèches, aucun ordre des extrêmes inféré ; symétrie aussi bonne, Brier différent de direction.
- 213. [20261206_s3r_exotic_stencil](../../../results/experiments/20261206_s3r_exotic_stencil/REPORT.md) : Queues de mémoire à loi de puissance comparées à exponentielle même âge moyen, champ distinct mais score non amélioré.
- 214. [20261206_s3r_exotic_suffix](../../../results/experiments/20261206_s3r_exotic_suffix/REPORT.md) : Suffixes ordonnés longs très rares, sacs plus couverts ; repli réduit mémoire, sans gain de direction.
- 215. [20261206_s3r_exotic_suture](../../../results/experiments/20261206_s3r_exotic_suture/REPORT.md) : Accumulation à seuil et remise à zéro après entrée/lacune, comparée lissages sans seuil, aucun gain.
- 216. [20261206_s3r_exotic_switch](../../../results/experiments/20261206_s3r_exotic_switch/REPORT.md) : Prototypes supervisés sur bloc séparé du décodeur avec embargo, ATLAS et labels déphasés concurrents, augmenter nombre n'aide pas.
- 217. [20261206_s3r_exotic_switchboard](../../../results/experiments/20261206_s3r_exotic_switchboard/REPORT.md) : Transitions jointes prix-volume face à indicateurs additifs et fréquence marginale ; pas précision directionnelle gagnée.
- 218. [20261206_s3r_exotic_syllable](../../../results/experiments/20261206_s3r_exotic_syllable/REPORT.md) : Prévision lettre (fenêtres chevauchantes) plus facile que direction ; mémoire améliore log-loss de lettre sans top1 ni direction, cible non exclue.
- 219. [20261206_s3r_exotic_syncopation](../../../results/experiments/20261206_s3r_exotic_syncopation/REPORT.md) : Syncopes réagissent sur presque toutes fenêtres mais très peu de bascules ; phase/impulsions décalées, pas périodicité démontrée.
- 220. [20261206_s3r_exotic_tacet](../../../results/experiments/20261206_s3r_exotic_tacet/REPORT.md) : Durées des pauses réaffectées aux transitions à mêmes marges, témoins meilleurs ; close stable ne signifie pas absence de transactions.

## Patterns utiles

- SIEVE : un champ témoin linéaire est identiquement nul par conservation de la somme. Même nombre de champs ≠ même capacité effective. SHEAF : augmenter taille à paramètres d'entraînement fixes ne donne pas une preuve de capacité.
- SYLLABLE est l'antécédent direct des diagnostics actuels de chevauchement de tokens : NLL de lettre et direction ne sont pas interchangeables. SUFFIX est limité par la couverture des mots, malgré repli.
- SILENCE et TACET séparent prix inchangé, ordre des pauses et activité ; SYNCOPATION distingue token actif et décision modifiée. SUTURE/SWITCH confirment que changer horloge/prototypes n'est pas à lui seul une solution.
- SPINE inclut une vraie marge de non-infériorité ; SPLICE distingue combinaison réelle et réplication de champs qui modifie la pénalité. SESSION/SETTLEMENT illustrent l'écart entre horloge nominale, couverture et information disponible.
