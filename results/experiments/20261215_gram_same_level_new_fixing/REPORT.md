# GRAM : une valeur reconduite ne doit pas compter comme un nouveau fixing

[Protocole](PROTOCOL.md) · [rejeu](check.js) (`node check.js`) · [métriques](metrics.json). 16 807 chemins synthétiques de cinq jours, deux instants de lecture par jour, aucun prix réel.

Sur les **36 015** clôtures où le niveau ne change pas, **24 010** correspondent à un nouveau fixing au même niveau et **12 005** à la reconduction d’un fixing antérieur. Le token « niveau + variation » laisse une ambiguïté AM/PM/reconduction sur **144 060 des 168 070 origines**. Ajouter l’âge en jours divise par deux les origines ambiguës, à **72 030**, mais ne distingue pas deux fixings différents publiés le même jour. Le type et l’âge en demi-journées rendent les états observés non ambigus sur cette fixture. Le test du matin exclut de la valeur visible les branches PM non publiées.

Implication : une source inchangée n’est ni automatiquement un marché plat ni automatiquement fermée. Conserver l’identité de l’événement reçu, l’instant où il est observable et le type de repli, notamment pour le [fixing d’or utilisé par GLD](../20261215_world_gld_fixing_am_fallback/REPORT.md). Les classes ne permettent pas de deviner l’apparition d’un futur prix : elles évitent de compter une reconduction ou un repli comme une deuxième lecture de marché. Pas de score marché ; réserve fermée.
