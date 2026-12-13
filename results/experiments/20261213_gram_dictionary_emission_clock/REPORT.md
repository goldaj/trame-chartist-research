# GRAM · Le plus long mot ne se publie pas toujours à sa dernière lettre

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **177 147 paires dictionnaire/flux**, 885 735 préfixes incomplets vérifiés. Le journal en ligne est toujours un préfixe du découpage final, et vider le tampon à la vraie clôture reproduit exactement le plus long mot glouton.

Sur **783 696** tokens finaux :
- **417 096 (53,22 %)** sont publiés à l'instant de leur dernière lettre ; **366 600 (46,78 %)** à la lettre suivante, qui invalide toute extension.
- **125 058 (15,96 %)** sont confirmés par la clôture explicite, inclus dans les émissions sans délai en unités de lettres.
- Forcer la clôture à chaque préfixe annoncerait **279 186 frontières** absentes du parse final, affectant **151 731 paires (85,65 %)**.

Un retard d'une seule lettre dans ce dictionnaire préfixe-fermé suffit à empêcher toute rétraction : quand la prochaine lettre est incompatible, on sait que le tampon d'avant est maximal. Cette lettre peut arriver bien plus tard sur une horloge événementielle ; on ne lui attribue pas une durée de calendrier. **Décision :** conserver `fin_du_contenu` et `émis_à` séparément pour toute adaptation intra-heure ; ne pas utiliser une longueur de token encore ouverte. Banc synthétique seulement, aucun fit ni score BTC.
