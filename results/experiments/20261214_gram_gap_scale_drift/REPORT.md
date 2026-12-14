# GRAM · Les rangs glissants ne stabilisent pas seuls la grammaire après un choc

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

Sur 46 656 suites de six pas, le trajet discret d’origine donne 6 694 fermetures. Après multiplication par trois :

| Situation | Fixe : fermetures | Rang causal : fermetures | Rang causal : originales perdues / nouvelles |
|---|---:|---:|---:|
| Échelle haute, chauffe haute | 0 | 10 952 | 402 / 4 660 |
| Choc à la première lettre, chauffe basse | 0 | 96 | 6 618 / 20 |
| Choc aux trois dernières lettres | 4 752 | 8 516 | 1 908 / 3 730 |

Le rang glissant reste dépendant de l’âge et de la composition de la fenêtre. Même après chauffe, il récupère des événements mais en fabrique d’autres ; au milieu du segment il est moins fidèle aux fronts initiaux que la coupe fixe (40 150 contre 44 714 sur 46 656, accords sans émission inclus). Le témoin connaissant le facteur conserve chaque front et contenu. La normalisation en rang n’est donc pas une réparation automatique de la chute de complétion déjà observée sur BTC : tester d’abord en marché la stabilité de la couverture hors transition et pendant la transition, avec un âge de fenêtre, sans ajuster la direction au même moment. Aucun BTC ni fit ni réserve. Rejeu : `node check.js`.