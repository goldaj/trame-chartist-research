# H1-147 · BISPECTRE

Les interactions de phase entre harmoniques atteignent **55,7166 % contre 55,7143 %** pour CUT. Le gain de **0,0023 point** tient à **une seule décision qui change** sur 43 800 origines, un seul pli annuel gagnant et une borne corrigée de zéro. Ni la répartition des amplitudes ni le témoin à phases brouillées ne sont battus de façon établie.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT seul | 55,7143 % | 0,245641995 |
| CUT + produits de phase | 55,7166 % | 0,245641855 |
| CUT + phases brouillées par heure UTC | 55,7143 % | 0,245641991 |
| CUT + amplitudes seules | 55,6936 % | 0,245642837 |

La fixture sépare deux chemins qui ont le même spectre d'amplitudes. Le brouillage conserve les amplitudes et le rang effectif centré en TRAIN vaut quatre pour chacun des trois bras. En revanche la plus grande différence de probabilité par rapport à CUT n'atteint que 0,0000554 : ce décodeur avec sa normalisation et sa pénalité donne très peu de poids aux nouveaux champs. Le résultat ne mesure donc pas l'ensemble des décodeurs possibles. Le même score qu'ACCORDAGE ne signifie pas la même décision : chacun change une origine différente. Le test d'égalité des deux sorties ne doit pas reposer sur le score seul.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_147_BISPECTRE.md) · [Code](../../../research/s3r_exotic/bispectre.py) · [Agrégats](metrics.json). Fixtures spectrales, rotations circulaires, échelle et causalité passées, CUT reproduit au bit près, replay octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.bispectre --manifest input-manifest.json --out exotic147`. Réserves intactes.
