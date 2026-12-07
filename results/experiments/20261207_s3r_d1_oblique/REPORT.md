# D1-312 OBLIQUE — une coupure apprise non bayésienne

[Protocole](../../../research/s3r_d1/PROTOCOL_312_OBLIQUE.md) · [Code](../../../research/token_grammar/oblique_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Ridge sur 12 champs | 51,944 % |
| Arbre à une coupure sur 12 axes | 51,404 % |
| Même arbre, 12 axes + 12 projections obliques | 52,640 % |

1 826 origines ; l'arbre oblique change 373 décisions. Gain descriptif de +1,236 point contre axes (IC95 mensuel [−0,502 ; +3,124]) ; −1,880 point face à TWIN [−3,937 ; +0,339]. Brier 0,248029 contre 0,247736. La recherche d'une coupure mélangeant plusieurs champs reste sous le repère et n'établit pas un effet. Elle compare 24 candidats à 12 ; gain de représentation et budget ne sont pas séparables sur cet essai.

Seuils et corrections appris en TRAIN seulement, vérifications de causalité et de repli, deux calculs CPU identiques. Réserve fermée ; pas de retouche des projections après résultat.
