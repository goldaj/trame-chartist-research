# GRAM · Deux flux manquants empêchent souvent de savoir le signe, moins souvent de prouver un désaccord

| Encodage, 98 415 situations synthétiques | Signe du total | Coexistence d’une hausse et d’une baisse |
|---|---:|---:|
| Remplacer les deux manques par zéro : erreur | 31,55 % | 20,85 % |
| Reporter les deux anciens signes : erreur | 40,02 % | 18,72 % |
| Conserver le masque : part où l’on peut conclure | **12,35 %** | **61,73 %** |
| Erreurs parmi les réponses données par le masque | 0 / 12 150 | 0 / 60 750 |

Si les quatre signes visibles totalisent plus de deux en valeur absolue, deux valeurs manquantes ne peuvent plus changer le signe du total. Un signe de chaque sens déjà visible suffit également à certifier le désaccord. Sinon, le token dit **inconnu**, pas « stable » ni « toutes les sources sont d’accord ». Les formules correspondent exactement aux neuf complétions sur chaque configuration de masque. Le nombre de certificats n’est pas un taux de prédiction : on s’abstient ailleurs.

Le report ancien est parfait quand on force la persistance, mais avec retournement forcé il rate le signe sur **5 190 cas sur 10 935** et le désaccord sur 2 700. L’encodeur ne doit pas confondre **état antérieur disponible** et **état courant observé**. Application proposée au [token des routes USDA](../20261216_world_usda_grain_holiday_mask/REPORT.md) : garder l’âge et l’état ancien comme champs séparés, sans en faire des substituts automatiques. Fixture exhaustive, pas de fréquence de marché ni de direction prévisible.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Comptes](results.json).
