# D1-193 OFFBEAT — le contretemps de volume dans une journée

Former les 24 rendements log horaires de la journée UTC finie, premier rendement lié au dernier prix de la veille. Découper en six groupes de quatre heures. Chaque champ vaut la somme des produits rendement×volume accentués (+1,−1,+1,−1), divisée par la somme absolue de ces produits avant accent. Si dénominateur nul, mettre zéro. Six champs. Le dessin des accents se répète, mais seules les variations appuyées par leur propre volume ont du poids.

Témoins de même dimension : accent en groupes (+1,+1,−1,−1) et accent alterné avec volume uniforme, plus TWIN seul. 1 826 dates UTC Bitstamp 2017–21 ; ridge annuel D1-177, embargo 20 jours, identité de TWIN38. Fixtures de signe, volume et unité/futur/lacune. BA/Brier et bascules, bootstrap apparié mensuel 2 000 seed 20261206, correction à trois témoins 5 % et 4/5 années gagnées. Deux passages identiques, aucune année réservée ni données par cas publiées.
