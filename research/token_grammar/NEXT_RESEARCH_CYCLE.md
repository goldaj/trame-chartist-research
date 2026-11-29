# S3-R — nouveau cycle de recherche sur les langages chartistes

**Décision du propriétaire : 29/11/2026. Premier chantier à la reprise (SCI-00 P1). Statut : planifié, recherche en pause.** Ce document fixe la démarche et les critères de passage, pas le protocole chiffré final ni une autorisation de lancer des expériences.

## 1. Question scientifique

Quelle traduction causale des courbes en unités de langage préserve l'information utile et facilite la prédiction du sens ET de l'amplitude des variations futures ?

Les campagnes S1–S3.1G ont beaucoup approfondi les rendements quantifiés, bins signés/quantiles, embeddings et objectifs associés. Elles n'ont pas démontré d'avantage robuste. Elles ne couvrent pas l'espace des langages possibles. Repartir du problème, non de l'hypothèse que G2, le Transformer ou un vocabulaire discret doit gagner. **Recommencer le cycle expérimental, pas jeter les résultats ou les outils acquis.**

## 2. Explorer des familles réellement distinctes

Les pistes ci-dessous sont un inventaire initial non exhaustif, à compléter par une revue de l'état de l'art au lancement. Chaque famille doit apporter une hypothèse falsifiable, pas seulement un changement de taille de vocabulaire.

| Famille | Unité de langage possible | Hypothèse à vérifier |
|---|---|---|
| Références historiques G0a/G0b/G1/G2 | Retour quantifié, continu, bins fixes/quantiles | Témoins reproductibles, pas favoris |
| Factorisation | Signe, amplitude, durée, résidu, volatilité passée | Meilleure conservation de l'information et composition |
| Patches | Groupes de bougies fixes ou de longueurs variables, formes et trajectoires | Motifs locaux et compression du contexte |
| Bougies structurées | Corps, mèches, range, gap, volume, qualité | Information complémentaire au close ; ablation OHLCV séparée |
| Événements causaux | Impulsion, range, cassure, retournement confirmé, durée | Segmentation adaptée aux mouvements ; aucune confirmation future antidatée |
| Motifs et syntaxe | Primitives composables, enchaînements, relations entre mouvements | Une grammaire explicite peut représenter les structures temporelles |
| Codebook appris | Clusters, VQ, tokenisation apprise de sous-séquences | Découvrir des motifs plutôt que les imposer ; entraînement train-only |
| Hiérarchie multi-échelle | Tokens M1/H1/D1, tendances et sous-mouvements | Représenter les relations entre échelles sans lire de clôture future |
| Hybrides et continus | Token discret + résidu, embeddings continus, représentation multi-canaux | Éviter la perte irréversible d'amplitude ; comparables aux témoins continus |

Étudier aussi les modes de segmentation (temporelle, adaptative, événementielle, multiscalaire), les frontières, le vocabulaire, la syntaxe, les unités de temps, les règles de composition et le décodage vers les prix. Un langage ne se résume pas à nommer des bins de rendement.

## 3. Cycle scientifique obligatoire

| Jalon | Travail | Critère de passage |
|---|---|---|
| R0 — Capitalisation | Inventorier résultats négatifs/positifs, code, cohortes, protocoles et preuves disponibles ; identifier ce qui peut être réutilisé et ce qui doit être reproduit. Auditer sampling M1, calibration, biais et fuites (SCI-01, TECH-06). | État des preuves explicite ; plan de séparation temporelle et d'échantillonnage documenté. |
| R1 — Conception | Revue de littérature, taxonomie, hypothèses alternatives, fiches et identifiants stables pour les candidats. | Plusieurs familles distinctes, règles de segmentation/encodage/décodage et hypothèses falsifiables. |
| R2 — Qualification des codecs | Fixtures artificielles, contrôles adversariaux de causalité, invariance de préfixe, trous, échelles, bougies plates, extrêmes et frontières. Mesurer reconstruction, perte signe/amplitude, compression et coût. | Codec causal et reproductible ; refus explicite des candidats invalides. Une bonne reconstruction ne prouve pas une bonne prédiction. |
| R3 — Protocole comparatif | Réutiliser et auditer l'appareil S1/S2/S3, baselines, scorecards, bootstrap par blocs, traçabilité V2 et archivage. Préenregistrer matrice, dates, cohortes, budgets, critères de succès/échec, multiplicité et règles de sélection. | Protocole versionné et figé avant résultats ; runners/panels testés hors ligne ; compatibilité des cohortes vérifiée selon contrôles existants. |
| R4 — Pilotes | Si autorisé, tester les candidats sur fixtures puis pilotes réels exploratoires appariés, à ressources limitées. | Faisabilité et intégrité des essais ; résultats complets, même négatifs ; aucun classement confirmatoire. |
| R5 — Comparaisons approfondies | Pour les candidats retenus selon R3, rejouer le cycle entraînement, convergence, calibration, erreurs direction/amplitude, ablations pertinentes, règles d'inférence et robustesse par périodes/régimes. | Matrice complète, incertitude et coûts ; aucune adaptation post-hoc non déclarée. |
| R6 — Sélection et confirmation | Sélectionner une courte liste argumentée ou prononcer No-Go ; figer candidats et protocole confirmatoire (SCI-02), puis validation indépendante uniquement si autorisée. | Supériorité reproductible avec incertitude, ou conclusion indéterminée/négative. Seulement ensuite envisager scaling, Mamba, LFM3 et autres architectures. |

Ne pas rejouer mécaniquement toutes les grilles historiques pour chaque idée : éliminer tôt les codecs invalides/coûteux selon des règles fixées à l'avance. En revanche, aucun candidat déclaré supérieur ne saute les étapes de qualification et de comparaison nécessaires.

## 4. Règles de comparaison

- **Même information en entrée** pour isoler l'effet du langage : mêmes prix, origines, cibles, horizons, temps physique d'historique, fenêtres de validation et graines. Comparer les apports d'OHLCV ou multi-échelles dans des bras distincts ; fournir aux témoins la même information additionnelle. Comparer le nombre de tokens et le budget de calcul dans des analyses séparées si les contraintes ne peuvent pas être simultanément égalisées.
- **Même appareil de mesure** : backbone et objectif communs lorsqu'ils sont compatibles, budget d'optimisation et de recherche de paramètres comparable, complexité et coût de tokenisation comptabilisés. Si des architectures propres à une grammaire sont indispensables, les isoler dans une étude secondaire, ne pas attribuer leur gain à la grammaire seule.
- **Témoins** : persistance du prix, prior directionnel, drift/momentum simples, Ridge ou autres baselines pertinentes, représentations historiques G0a/G0b/G1/G2 et candidat continu sans tokenisation. Rejouer sur les mêmes cas quand les preuves historiques ne permettent pas une comparaison appariée.
- **Causalité** : aucun token disponible avant les observations qui le constituent ; normalisation, vocabulaire, quantiles et codebooks entraînés sur TRAIN uniquement ; gérer le recouvrement des cibles et les frontières temporelles. Les événements rétrospectifs de chartisme ne sont pas des entrées disponibles à la date du mouvement.
- **Mesures** : perte d'information et taux de reconstruction en amont ; en prédiction, balanced accuracy, accuracy, MAE du prix USD/bps, erreur absolue d'amplitude, calibration/Brier pour la probabilité réellement servie, couverture/abstention, biais et collapse monoclasse. Mesurer la dispersion temporelle et entre graines, la performance par régime, mémoire, débit, paramètres et temps/coût. Évaluer les deltas sur mêmes cas, bootstrap temporel et multiplicité ; ne pas traiter graines ou règles comme observations indépendantes. Les horizons D1/H1/M1 restent séparés.
- **Données** : ancien MONITOR 2020–2021 et DEV 2022–2025 sont déjà explorés ; 2022–2025 ne sert pas à sélectionner de nouvelles variantes, conformément aux consignes. Définir les partitions de la nouvelle exploration sans transformer un ancien jeu exploré en test indépendant. Holdout 2026 gelé, ne pas l'ouvrir pour arbitrer les candidats ; toute confirmation sur une période réellement indépendante exige autorisation et protocole préenregistré. Le contrôle renforcé d'identité du corpus reste différé selon TECH-02, sans abroger les contrôles existants.
- **Aucune conclusion imposée** : un gain de MAE obtenu en contractant artificiellement l'amplitude ne suffit pas ; le candidat doit être évalué conjointement sur sens, amplitude et robustesse à coût justifiable. Un score exploratoire faible ou nul est un résultat à archiver. Aucun trading, PnL fictif ou rendement garanti.

## 5. Dossier de chaque essai et sélection finale

Fiche candidat : ID/version, hypothèse, segmentation, alphabet, syntaxe, encodeur/décodeur, disponibilité temporelle, informations conservées/perdues, coût et critères de rejet. Les candidats nouveaux, historiques, abandonnés et négatifs restent dans le registre.

Chaque campagne suit [results/README.md](../../results/README.md) et son manifeste : protocole gelé, code propre, commandes, environnement, cohortes, graines, paramètres, hashes des états entraînés et checkpoints, sorties détaillées, échecs et limites ; copies durables vérifiées. Étendre les runners concernés avec la traçabilité avant leur utilisation réelle. Les artefacts CI ne sont pas l'archive définitive.

Livrables finaux : registre des candidats et essais, matrice de résultats appariés et incertitudes, analyses des gains/pertes, coût et limites, décision Go/No-Go justifiée par candidat. Une shortlist ne signifie pas validation financière ; aucun candidat n'est forcé de gagner. Les valeurs numériques exactes des seuils, budgets, dates et nombre d'essais seront préenregistrées à R3, avant observation des nouveaux scores.

[État de référence](../../docs/STATUS.md) · [Backlog](../../docs/BACKLOG.md) · [Consignes](../../AGENTS.md) · [Roadmap historique](ROADMAP_20261026.md)
