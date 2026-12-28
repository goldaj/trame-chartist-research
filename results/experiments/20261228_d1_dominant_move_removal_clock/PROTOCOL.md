# Protocole gelé — frontière causale de fragilité au mouvement dominant

Hypothèse : clore une clause lorsqu'un unique retour dominant détermine le signe du bilan, de sorte que son omission change strictement la direction. La clôture est irréversible et n'emploie aucune valeur future. 

- BTC/USD Bitstamp CSV épinglé a8f2da91cb00fce75117ba5bf000384f240abd56, lignes1–3654 FNV 8bc16902c74ab2e0, six fenêtres 2015–19/2020–21, amorce10, cible t+1.
- Accumuler log-retours nets et module max (premier en cas d'égalité). Dès longueur≥2, si signe somme et signe somme sans max sont strictement opposés, fermer. Sinon plafond8. Pour distinguer zéro tenir tolérance relative 1e-12×somme modules. Token duréee et paire signes net/résidu du dernier fermé, âge du segment actuel. Témoins FIXED longueur4 mêmes champs, LAST-REMOVE supprime dernière lettre plutôt que max, UNIT remplace variations par signes (même règle), LAG dernier token du pas précédent; tous conditionnés sur signe de clôture actuel. LAST, AGE, LENGTH, EMIT, JOINT, FIXED, LAST-REMOVE, UNIT, LAG.
- Fixtures 5^6 mots, quatre modes, vérification invariance de préfixe et réflexion; comparer clôtures/activations et tokens distincts. Dictionnaire classe équilibrée masse4, seuil>.5, TRAIN antérieur six fenêtres, BA NLL R/H brut, bootstrap1000 blocs30j graine20261228+année, borne5% descriptive. 54 évaluations. Pas de choix après DEV.
- CPU <60s, code et mesures agrégées seules, aucune valeur prix/poids/prédiction individuelle. Aucun 2022–26, pas de promotion, TWIN non apparié.
