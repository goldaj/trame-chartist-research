# GRAM : transitions connues, direction perdue

[Protocole avant essai](PROTOCOL.md) · [Code](check.mjs) : `node check.mjs`.

| Représentation | Coverage sur 2 formes inédites | Décisions correctes |
|---|---:|---:|
| Surface exacte | 0/2 | 1/2 (repli) |
| Type trié | 2/2 | 1/2 |
| Type et première lettre | 2/2 | 0/2 |
| Type et orientation | 2/2 | 2/2 |

Le multiensemble perd exactement le bit qui sépare la classe miroir. La première lettre crée des groupes renseignés, mais dans notre construction chacun emprunte la réponse de la forme miroir. La parité du mot fermé rétablit l'équivalence attendue : il n’y a pas de bit prématuré sur un préfixe de deux lettres, et le verdict est défini uniquement après la troisième. Ce test artificiel explique *comment* la couverture parfaite de [SURFACETRANSFER](../20261207_s3r_exotic_surfacetransfer/REPORT.md) peut coexister avec l’absence de progrès directionnel. Il ne prouve pas que l'orientation a le même rôle sur BTC : l'expérience de marché avec l’orientation a déjà échoué. Aucune nouvelle hypothèse de gain ou performance marché.