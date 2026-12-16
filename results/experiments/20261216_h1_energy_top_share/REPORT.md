# H+1 — Trois grands mouvements suffisent presque à égaler la concentration complète
Sur deux lots Bitstamp de 17 519 heures, modèles en ligne après notation, à cibles et cardinalité identiques pour les bras enrichis :

| État ajouté au ratio | Brier 2018–19 | Brier 2020–21 | Exact 2018–19 / 2020–21 |
|---|---:|---:|---:|
| Aucun | 0,206565 | 0,205063 | 27,26 % / 27,72 % |
| Concentration Herfindahl | **0,205729** | 0,204099 | 27,97 % / **28,60 %** |
| Part du pic seul | 0,206087 | 0,204401 | 27,57 % / 28,37 % |
| Part des trois plus grands | 0,205865 | **0,204046** | 27,79 % / 28,33 % |
| Parts des deux pics suivants (sans le premier) | 0,206177 | 0,204418 | **28,00 %** / 27,85 % |

Top-3 améliore la qualité probabiliste par rapport au ratio simple sur les deux lots. La différence top-3 contre Herfindahl change de signe (**+0,000136**, puis **−0,000053**) et les deux intervalles par blocs traversent zéro. Herfindahl reste une référence raisonnable : la forme ne se réduit pas de façon nette à une manière unique de mesurer la concentration. Test déjà exploratoire aux mêmes dates, pas un score de confirmation. Aucun changement de CUT sur le sens, ni ouverture de réserve.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats et intervalles](results.json).
