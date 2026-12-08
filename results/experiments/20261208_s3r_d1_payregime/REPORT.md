# D1-422 PAYREGIME — le salaire hebdomadaire comme contexte lent

Les trois derniers communiqués BLS décrivent le salaire hebdomadaire moyen reconstitué et la fréquence de divergence entre ce produit et le salaire horaire. Les valeurs sont utilisables au plus tôt le lendemain UTC de l'annonce, après retrait des deux éditions explicitement corrigées. Sur 1 826 jours, **1 511** satisfont les portes de source, **1 084** sont ajustables avec l'historique requis, répartis sur **35 éditions**. Le modèle donne un poids égal à chaque édition en entraînement.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| État hebdomadaire sur trois annonces | 54,325 % | 0,247753 | 43 |
| État hebdomadaire retardé | 54,029 % | 0,247792 | 42 |
| Dernière édition seule | 54,224 % | 0,247725 | 41 |
| Salaire horaire sur trois annonces | 53,834 % | 0,247774 | 31 |
| Âge d'annonce et marge, sans donnée de paie | 53,868 % | 0,247783 | 28 |

Écart face à TWIN −0,195 point, IC mensuel à 95 % [−0,828 ; +0,496]. Face à l'état retardé +0,297 point [−0,231 ; +0,888]. Pas de gain établi. Les 1 084 jours ne sont pas 1 084 publications indépendantes. Cette lecture lente n'est pas le pilote horaire limité à la réaction de 48 heures.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/payregime_d1.py). Tests : début de disponibilité, fin d'âge maximal, mutation d'une édition future et des labels hors TRAIN. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/payregime_d1.py daily422/a
```
