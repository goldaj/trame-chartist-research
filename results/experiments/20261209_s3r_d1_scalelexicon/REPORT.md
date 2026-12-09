# D1-650 · SCALELEXICON — transférer une syntaxe de H2 à H8

**Pas de gain sur la direction quotidienne.** Le transfert donne 52,503 % de précision équilibrée contre 54,521 % pour TWIN, sur les mêmes 1 826 jours : 134 corrections et 173 dégradations ; écart de −2,018 points, intervalle par mois [−4,416 ; +0,308]. Il ne bat ni les marges seules ni le témoin qui ignore l'ordre des symboles.

| Lecture | Direction J+1 | Bits par symbole H8, moins = mieux |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Marges seules | 53,147 % | — |
| Transfert H2→H8 | 52,503 % | 1,43678 |
| Signe de mèche inversé | 52,859 % | 1,44323 |
| Dictionnaire H8 natif | 52,783 % | 1,44760 |
| Fréquence simple H8 | 52,554 % | 1,43523 |

Le transfert code mieux les symboles que la syntaxe H8 native ici, mais pas mieux que les simples fréquences H8. Cette différence n'est ni un gain de direction ni une preuve de généralisation hors 2017–21. Les 6 456 usages de symboles ne sont pas 6 456 essais indépendants.

Le lexique et le décodeur de direction s'ajustent sur des origines distinctes et chronologiques ; leurs fenêtres de prix peuvent se chevaucher près de leur frontière. 1 614 origines ajustables, les 212 restantes restent à TWIN. Données BTC avant 2022 seulement. Deux replays identiques octet pour octet, agrégats et prédictions privées. [Protocole](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/scalelexicon_d1_650.py). Depuis le poste préparé : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/scalelexicon_d1_650.py daily650/a`.
