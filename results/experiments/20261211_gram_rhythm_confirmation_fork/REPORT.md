# GRAM — Une pulsation confirmée ouvre un nouveau tempo

Deux relectures identiques. **321 clôtures sur 4 096** mots (7,84 %), toutes sur un silence confirmé dans cette fenêtre. `00000010110` ferme, `00000001110` ne ferme pas malgré les mêmes extrémités, longueur et nombre d’impulsions.

Juste avant la clôture du premier mot, une période 3 et deux phases de période 4 minimisent le coût et annoncent le silence. Le silence arrive ; le coût reste quatre erreurs, mais une autre phase de période 4 devient admissible à nombre d’impulsions égal et elle rejoint les meilleurs. Les périodes 3 et 4 ne s’accordent plus sur le prochain bit. Le [lecteur corrigé](../../../research/trame_parallel/gram_rhythm_confirmation_fork_v2.js) applique explicitement la garde d’admission du protocole : une divergence entre des grilles qui étaient déjà toutes présentes ne compte pas. Aucun futur constant essayé ne déplace la clôture.

À éprouver contre le seul silence, le meilleur coût et le nombre d’impulsions à durée identique. Aucun marché ; le désaccord n’est pas une prévision du prochain bit.
