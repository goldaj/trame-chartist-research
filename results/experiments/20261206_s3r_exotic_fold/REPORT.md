# Cycle 57 · FOLD : faut-il atténuer les chocs vus à plusieurs échelles ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/1fbede083aee69c1516a4d8fb9e9b83f6c68c47f/research/s3r_exotic/PROTOCOL_57_FOLD.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un même choc repéré dans plusieurs fenêtres est atténué par l'inverse de la racine du nombre de répétitions. La cible, le décodeur, les neuf champs et le masque de CUT restent fixes. Environ 18,17 % des origines partagent un seul choc, 46,90 % en ont deux et 34,92 % trois (les 0,01 % de cas neutres sont gardés dans la cohorte).

| Année | Ancre | PIVOT | CUT | FOLD | Atténuation uniforme | Âges décalés |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,63 % | 53,56 % | 53,51 % | 53,63 % |
| 2018 | 56,66 % | 57,23 % | 57,29 % | 57,23 % | 57,32 % | 57,29 % |
| 2019 | 55,60 % | 57,19 % | 57,28 % | 57,31 % | 57,28 % | 57,28 % |
| 2020 | 56,00 % | 56,58 % | 56,83 % | 56,71 % | 56,70 % | 56,83 % |
| 2021 | 53,63 % | 53,55 % | 53,81 % | 53,65 % | 53,57 % | 53,81 % |
| Regroupé | 55,01 % | 55,54 % | 55,71 % | 55,64 % | 55,62 % | 55,71 % |

**Résultat négatif.** FOLD fait −0,08 pp face à CUT, et le bat une seule année. Le dernier témoin est dégénéré par construction : les âges ne diminuent pas dans les fenêtres emboîtées (si une nouvelle fenêtre sélectionne un autre choc, il est plus ancien), donc les décalages strictement croissants éliminent les coïncidences et annulent toute repondération. Il réplique CUT, pas un mélange d'identités factices. Le témoin uniforme reste distinct. Aucun changement de protocole après mesure ; aucun seuil de 60 % atteint ou confirmé.

Contrôles : copies du même choc, masque séparé, âge exact, neutralité et causalité CUSHION, égalité bit à bit des bras inchangés face à KNOT, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.fold --out exotic57`. [Provenance, métriques et comptages](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** quitter la repondération des chocs et tester des références de saisonnalité en « même heure des jours précédents », avec distances uniquement relatives et un témoin qui décale l'heure sans utiliser le futur.
