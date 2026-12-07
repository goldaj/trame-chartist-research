# H1-403 ISSUETENSION — frais en part des récompenses minières

[Protocole](../../../research/s3r_exotic/PROTOCOL_403_ISSUETENSION.md) · [Code](../../../research/token_grammar/issuetension_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Frais et prix, interaction avec subvention réelle | 55,578 % |
| Même interaction, subvention fictivement constante | 55,587 % |
| Prix seul | 55,605 % |
| Frais seuls | 55,688 % |

42 696 origines ajustées sur 43 800, mais seulement **1 781 jours** de source ajustés. Écart de −0,137 point face à CUT (IC95 mensuel [−0,243 ; −0,032]) et −0,010 point face au témoin à subvention constante (IC95 [−0,023 ; +0,002]). Brier 0,245595 contre 0,245642 ; pas de gain directionnel. La part active ne dépasse pas non plus les champs prix ou frais seuls dans ce test. Ce n'est pas une conclusion sur l'effet de tous les halvings.

Jour de transition exclu, délai des compteurs supposé de trois jours pleins et non vérifié à l'époque, deux replays CPU identiques. Réserve fermée ; pas de mesure d'effet intrajournalier, ni de retouche du délai.
