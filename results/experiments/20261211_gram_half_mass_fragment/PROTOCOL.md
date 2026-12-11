# GRAM — la moitié exacte ne tient plus en un morceau

Flux de poids positifs 1…4. Dès longueur 3, noter la première coupe où un intervalle contigu a exactement la moitié de la masse du préfixe. Plus tard, première longueur 4…8 où la moitié est atteinte par sous-ensemble mais plus par intervalle contigu (les masses impaires ne décident rien). Champs : durée, cardinal minimal, nombre de fragments minimal à cette cardinalité, multiplicité des témoins. Le témoin doit conserver histogramme et même durée ; la règle se compare à la faisabilité simple et au dernier état ouvert connu.

Fixture préspécifiée des 4^8 mots : causalité au suffixe, aucun mot constant positif, multiplicité paire par complément, exemple même inventaire avec frontière différente. Aucun marché. `node research/trame_parallel/gram_half_mass_fragment.js`.
