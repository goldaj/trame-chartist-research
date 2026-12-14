# GRAM · Deux votes qui s’accordent plus souvent ne sont pas forcément plus fiables

Deux parseurs simulés font chacun **57 %**. La référence indépendante fait **55 %**. Voici les scores analytiques, reproduits à la fluctuation de tirage près :

| Part d’erreur partagée | Fréquence d’accord | Fiabilité de l’accord | Score global : suivre les accords |
|---|---:|---:|---:|
| 0 % | 50,98 % | 63,73 % | 59,45 % |
| 50 % | 75,49 % | 59,27 % | 58,23 % |
| 100 % | 100 % | 57,00 % | 57,00 % |
| Extrême inverse, aucun cas deux fois faux | 14,00 % | 100 % | 61,30 % |

Le calcul est exact : si les deux voix justes coïncident avec probabilité J et les deux fausses avec probabilité E, le remplacement vaut `55 % + 0,45×J − 0,55×E`. L’extrême inverse atteint aussi un plafond oracle de **93,70 %** sur les seuls désaccords, précisément parce qu’il y en a beaucoup, pas parce que la bonne voix est identifiable. Dans TRAME, deux découpages partageant le même prix peuvent avoir des erreurs communes ; il faut mesurer ces erreurs, et ne pas lire l’accord brut comme deux confirmations indépendantes. Les scores simulés ci-dessus ne disent pas qu’un régime similaire est présent au marché. `node run.js`.
