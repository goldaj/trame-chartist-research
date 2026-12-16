# J+1 — GDPNow ne corrige aucune erreur que le menu DVOL ne corrige déjà
Sur **91 jours** du T4 2021, DVOL+spot (entraîné sur 85 jours antérieurs, secours TWIN) couvre 72 jours, GDPNow en couvre 7, et 5 sont communs. La fusion DVOL fait **59,28 % contre 58,21 % pour TWIN**, 7 réparations et 6 dégâts. Son écart à TWIN n'est pas robuste : intervalle hebdomadaire descriptif **[−3,56 ; +5,61] points**.

- **GDPNow seul : 57,13 %.** Sa seule réparation est aussi une réparation DVOL. Lui donner la main seulement quand DVOL manque ne change **aucune** décision.
- **Témoin calendrier sans lire GDPNow : 60,39 %** s’il annonce « baisse » aux dates GDPNow quand DVOL manque, soit **une seule décision gagnante de plus**. Borne inférieure unilatérale descriptive **54,07 %**, très loin de la confirmation. Ce n'est pas un candidat validé.
- **Oracle rétrospectif DVOL : 65,89 %.** Ajouter GDPNow n'augmente pas ce plafond ; ajouter le calendrier seul lui donne une seule correction supplémentaire (**67,00 %**). Rien ne dit comment les sélectionner à l'avance.

La disponibilité de la source ne suffit pas à démontrer une information nouvelle. Contrôle UTC passé, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Détails et intervalles](results.json).
