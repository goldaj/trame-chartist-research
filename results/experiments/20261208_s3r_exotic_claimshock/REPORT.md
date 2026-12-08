# H1-599 · CLAIMSHOCK

Six annonces DOL consécutives du printemps 2020, archivées séparément. Niveaux antérieurs et variations vérifiés pour 12 séries-annonces. Les deux calendriers de référence diffèrent toujours d’une semaine. Toutes les annonces de cette tranche sont à 12 h 30 UTC ; marge hypothétique d’une heure et première clôture strictement après : 14 h UTC. Cela ne démontre pas l’heure effective de réception.

| Annonce originale | Demandes initiales, var. | Assurés en cours, var. |
|---|---:|---:|
| [2020-03-19](https://www.dol.gov/newsroom/releases/eta/eta20200319#page=1) | +33,18 % | +0,12 % |
| [2020-03-26](https://www.dol.gov/newsroom/releases/eta/eta20200326#page=1) | +1064,18 % | +5,93 % |
| [2020-04-02](https://www.dol.gov/newsroom/releases/eta/eta20200402#page=1) | +101,03 % | +69,79 % |
| [2020-04-09](https://www.dol.gov/newsroom/releases/eta/eta20200409#page=1) | -3,80 % | +143,71 % |
| [2020-04-16](https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/20200632.pdf#page=1) | -20,71 % | +60,84 % |
| [2020-04-23](https://www.dol.gov/newsroom/releases/eta/eta20200423#page=1) | -15,47 % | +34,12 % |

Première baisse observée des demandes initiales le 9 avril, aucune baisse des dossiers persistants sur la tranche ; trois désaccords sur six, tous à partir du 9 avril. Aucune inversion de signe parmi les cinq transitions comparables si on compare au niveau publié la semaine précédente plutôt qu’à sa révision. La révision moyenne ne doit toutefois pas masquer les gros écarts ponctuels : 219 000 demandes pour l’édition du 9 avril. L’édition du 19 mars intégrait aussi l’ajustement saisonnier annuel ; ne pas rétroinjecter cette série dans les origines antérieures à l’annonce. Ces six éditions sont un seul épisode de crise, pas six réplications indépendantes d’un choc. Pas de score BTC.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/claimshock_h1.py). Replay exact deux fois : `python -m research.token_grammar.claimshock_h1 EXTRAITS.json METRIQUES.json`, structure des extraits (gardés localement) : `date` YYYYMMDD, `url`, date `embargo` en anglais, deux phrases distinctes `initial` et `continuing` du résumé ajusté (enlever le Markdown), trier par annonce. Réserve fermée.
