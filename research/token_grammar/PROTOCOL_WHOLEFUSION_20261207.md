# H1-379 / D1-299 WHOLEFUSION — mélanger les familles, pas compter les variantes comme des votes

Fusion de sorties de direction déjà calculées, pas réentraînement de toutes les architectures. Avant d'ouvrir les sorties, liste figée par famille et noms d'implémentation, choisie pour la couverture des idées (un bras candidat connu par expérience, pas le score maximal). Toute date et cible doivent correspondre bit à bit à CUT H1 ou TWIN D1 ; un fichier sans sortie comparable reste exclu, pas de réintégration par sélection de résultats. Noms des familles : rythmes, marchés/financement, macro, chaîne, multi-échelles, géométrie, découpages/modèles. Les données M2/GLD/S&P, les adjudications, le halving et les études hors de ce jeu qui n'ont pas de sorties compatibles ne sont pas incluses. Pas de nouveau téléchargement ou de réserve.

Manifeste (numéro, colonne) :
```json
{
  "H1": {
    "rythme": [
      [
        102,
        "rhythm"
      ],
      [
        151,
        "poly"
      ]
    ],
    "marches": [
      [
        206,
        "slipknot"
      ],
      [
        245,
        "carrywedge"
      ],
      [
        371,
        "cross"
      ]
    ],
    "macro": [
      [
        195,
        "treasury"
      ],
      [
        226,
        "cpiletter"
      ],
      [
        229,
        "workprint"
      ],
      [
        267,
        "bondweave"
      ],
      [
        272,
        "cotmargin"
      ]
    ],
    "chaine": [
      [
        284,
        "blockbeat"
      ]
    ],
    "multiechelle": [
      [
        327,
        "cross"
      ],
      [
        330,
        "cross"
      ],
      [
        332,
        "cross"
      ],
      [
        367,
        "cross"
      ]
    ],
    "geometrie": [
      [
        343,
        "cross"
      ],
      [
        369,
        "cross"
      ],
      [
        370,
        "cross"
      ]
    ],
    "decoupage_modeles": [
      [
        101,
        "w32s64"
      ],
      [
        374,
        "adaptive_bayes"
      ],
      [
        375,
        "adaptive_reservoir"
      ],
      [
        378,
        "adaptive_real"
      ]
    ]
  },
  "D1": {
    "rythme": [
      [
        75,
        "rhythm"
      ]
    ],
    "marches": [
      [
        59,
        "basis"
      ],
      [
        80,
        "funding"
      ],
      [
        159,
        "fundingecho"
      ],
      [
        290,
        "cross"
      ]
    ],
    "macro": [
      [
        120,
        "treasury"
      ],
      [
        141,
        "macrocross"
      ],
      [
        151,
        "cpiwindow"
      ],
      [
        155,
        "policymix"
      ],
      [
        198,
        "cotmargin"
      ]
    ],
    "chaine": [
      [
        76,
        "blockclock"
      ],
      [
        292,
        "cross"
      ]
    ],
    "multiechelle": [
      [
        251,
        "cross"
      ],
      [
        253,
        "cross"
      ],
      [
        255,
        "cross"
      ],
      [
        287,
        "cross"
      ]
    ],
    "geometrie": [
      [
        224,
        "relayvolume"
      ],
      [
        230,
        "loopspool"
      ],
      [
        262,
        "cross"
      ],
      [
        288,
        "cross"
      ],
      [
        289,
        "cross"
      ]
    ],
    "decoupage_modeles": [
      [
        294,
        "adaptive_bayes"
      ],
      [
        295,
        "adaptive_knn"
      ]
    ]
  }
}
```

Calculer chaque écart de marge (probabilité moins seuil propre) par rapport à la marge du repère. Témoins : référence, moyenne à poids égaux des sept familles, famille seule, Ridge utilisant toutes les sorties, Ridge à sept moyennes de famille, et Ridge avec toutes les sorties ainsi que 21 interactions entre familles ; pour ce dernier, placebo mêmes champs décalés de sept jours. La moyenne applique la moyenne des écarts bruts au repère. Pour Ridge, normaliser les écarts par écart-type TRAIN avec plancher 0,02, clip ±5, puis centrer selon le Ridge de référence (λ 0,1, demi-correction). Les produits utilisent les moyennes standardisées d'abord et sont bornés ±5. Pas de poids sélectionnés sur les résultats. H1 min. 720 TRAIN, embargo 20 heures ; D1 min. 90 TRAIN, embargo 20 jours. Plis mensuels, régime de fallback des sources internes conservé, retour exact au repère lorsqu'un mois n'est pas ajustable. Tout placebo exige une origine précédente exactement disponible ; mêmes origines pour les comparaisons ajustées. Mesurer BA, Brier, corrections et dégradations, priorités du contraste 7 familles avec/sans interactions et du placebo, bootstrap apparié mensuel 2 000, deux réexécutions exactes. Fusion rétrospective, pas de confirmation indépendante ni de performance future promise. Continuer les nouveaux découpages, les modèles différents et la macro en parallèle.
