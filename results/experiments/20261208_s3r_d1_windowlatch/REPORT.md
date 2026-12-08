# D1-416 WINDOWLATCH — retenir le dernier signe qualifié

L'automate retient la direction du dernier mouvement dépassant à la fois un seuil de volume relatif et d'amplitude, au lieu de retomber à zéro entre deux impulsions. Sur 1 706 fenêtres ajustables parmi 1 826 jours, **53,55 %** des heures qualifient comme impulsions. Face au témoin à impulsions identiques mais sans mémoire, l'état final change dans **53,11 %** des fenêtres et le token complet dans **97,01 %**.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Retour de signe persistant | 52,080 % | 0,248061 | 216 |
| Mêmes impulsions, sans mémoire | 52,809 % | 0,247788 | 208 |
| Volumes tournés | 52,664 % | 0,247927 | 236 |
| Marges seules | 52,707 % | 0,247774 | 188 |

Écart face à TWIN −2,441 points, IC mensuel à 95 % [−4,067 ; −0,734]. Face aux mêmes impulsions sans mémoire −0,729 point [−2,000 ; +0,512]. La mémoire modifie fortement le token, mais n'établit aucun gain dans ce test. Il ne prédit pas le prochain symbole.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/windowlatch_d1.py). Tests : deux impulsions opposées séparées par une portion faible, cas sans impulsion et causalité de la source. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/windowlatch_d1.py daily416/a
```
