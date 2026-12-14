# H1 — remplacer l'amplitude brute par son rang ne gagne pas au transfert

Même tête et mêmes **8 732 heures** TRAIN 2016, **8 753 heures** MONITOR 2021, autant de labels strictement appariés à CUT, embargo d'une heure. Le seul champ changé est le momentum : niveau brut contre rang interne de l'amplitude signé, avec égalités à rang moyen.

| Fenêtre | Retour brut | Retour ramené à son rang | Décisions modifiées |
|---|---:|---:|---:|
| Douze minutes UTC | 49,989 % | 49,900 % | 233 |
| Douze minutes actives | 49,504 % | 49,482 % | 2 604 |
| Durée appariée | 50,015 % | 49,720 % | 1 350 |
| CUT apparié | **53,805 %** | **53,805 %** | — |

L'horloge active rankée modifie presque **30 %** des décisions par rapport à la version brute, mais son delta est **−0,022 point**, IC95 par jour [−1,047 ; +1,040]. Elle ne se sépare pas du témoin brut ni ne rejoint CUT. Le problème de cette famille n'est donc pas résolu en supprimant l'unité des amplitudes. Pas de raisons de prolonger les déclinaisons sur ce même lot, et aucun réglage après lecture.

Reproduction : `python h1_activity_rank_transport.py` depuis la racine des sorties gelées (NumPy, scikit-learn, CSV avec empreintes). Sans réserve ni valeur individuelle.
