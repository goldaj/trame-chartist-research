# GRAM : le premier franchissement a une horloge et un rang distincts

[Protocole](PROTOCOL.md) · [Code](check.mjs) · Rejeu : `node check.mjs`.

Les 28 partitions ordonnées de 9 en 3 tailles positives ont la même heure de franchissement et le même côté à chaque seuil (les trois exécutions étant de même signe à la même milliseconde). Mais le **rang du premier franchissement est ambigu à 7 seuils sur 9** : jusqu'à 3 rangs possibles, par exemple au seuil 4, selon que les exécutions sont 4+1+4, 2+2+5 ou 1+1+7. Le dépassement est ambigu à 8 seuils sur 9, jusqu'à 7 valeurs. Conserver les deux volumes préfixes permet le rejeu exact des 28 cas. La comparaison de deux côtés opposés confirme que les fusionner changerait aussi la direction du premier passage.

**Implication.** Un découpage dont la ponctuation est « premier passage en temps d'échange et côté » peut profiter de la compression locale — une fois le groupe clos. Un découpage dont la ponctuation est « rang du passage ou taille de l'excès » a besoin de davantage que volume et multiplicité. La simple conservation de l'OHLC et du volume ne qualifie pas un substitut à ces tokens. Fixture, pas de preuve et pas de score marché.