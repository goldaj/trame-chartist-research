# H1-684 SWAPFUNDINGCLOCK : la même parution montre deux sens de variation des swaps

Sources Fed H.4.1 de mars–avril 2020, Table 1 uniquement. Chaque ratio compare swaps et crédit des banques de réserve **dans la même colonne**. Les données hebdomadaires et celles du mercredi ne répondent pas à la même question.

| Édition Fed | Swaps / crédit, moyenne de semaine | Swaps / crédit, mercredi | Première origine H1 retenue UTC |
|---|---:|---:|---|
| [5 mars](https://www.federalreserve.gov/releases/h41/20200305/) | 0,0012 % | 0,0011 % | 6 mars 06 h, date seule |
| [12 mars](https://www.federalreserve.gov/releases/h41/20200312/) | 0,0014 % | 0,0014 % | 13 mars 05 h, date seule |
| [19 mars](https://www.federalreserve.gov/releases/h41/20200319/h41.pdf) | 0,0010 % | 0,0010 % | 19 mars 21 h, annonce 16 h 30 EDT |
| [26 mars](https://www.federalreserve.gov/releases/h41/20200326/h41.pdf) | 3,396 % | 3,950 % | 26 mars 21 h, annonce 16 h 30 EDT |
| [2 avril](https://www.federalreserve.gov/releases/h41/20200402/) | 5,880 % | 6,038 % | 3 avril 05 h, date seule |
| [9 avril](https://www.federalreserve.gov/releases/h41/20200409/h41.pdf) | 6,457 % | 5,924 % | 9 avril 21 h, annonce 16 h 30 EDT |

Entre le 2 et le 9 avril, la part des swaps **monte de 0,577 point** en moyenne hebdomadaire mais **recule de 0,114 point** sur les valeurs du mercredi. Même contraste des réserves rapportées au crédit (45,45 % → 46,25 % en moyenne ; 46,50 % → 45,90 % le mercredi). Un éventuel token doit conserver les deux axes plutôt que choisir la mesure dont le signe arrange le résultat. Le passage heure d'été est visible entre les deux éditions datées de mars. La sensibilité +1 h porte les trois origines horodatées à 22 h UTC ; l'heure formelle n'est pas le premier reçu machine. Pour tester une fenêtre immédiate, ne pas interchanger les trois horaires vérifiés et les trois débuts conservateurs.

[Protocole avant analyse](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/swapfundingclock_h1.mjs). Le parseur lit les colonnes sur les extraits Fed des éditions, contrôle la cohérence des montants et convertit America/New_York ; deux sorties identiques. Six éditions de crise ne constituent pas une cohorte de prévision. Aucun prix, aucun fit, aucun score ni accès aux réserves.
