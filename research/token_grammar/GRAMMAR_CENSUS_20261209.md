# Recensement des grammaires essayées (9 décembre 2026)

**Question.** Compter les grammaires réellement testées, pas les cycles, sorties de modèles, jeux de données ou audits. Unité principale : une règle de segmentation, alphabet ou composition des tokens conceptuellement différente, avec une preuve d’exécution sur des données historiques (indiquer séparément les fixtures). Un même découpage réutilisé à H+1 et J+1, réentraîné, appliqué à une nouvelle période ou devise, ou seulement retouché par un seuil ne rajoute pas une grammaire. Deux mécanismes qui produisent des décisions identiques sur ce lot ne sont pas forcément des alias. Témoin et variante purement paramétrique n’ajoutent rien ; un mécanisme autonome utilisé comme témoin peut être classé séparément, sans recompter s'il a déjà son identifiant.

Registre : identifiant canonique / découpage / alphabet et champs / composition / références d’exécution / horizon(s) / statut (confirmé, doublon, modèle seul, source/audit, ambigu, fixture). Exemples : une clause fermée sur un motif répété et un trigramme absent dont les deux bigrammes sont attestés sont deux règles distinctes ; USD/PAXG appliqué à l’une des règles est ici une variante d’entrée, non une nouvelle règle. Une simple mesure de corpus ou la même grammaire avec une autre perte n’est pas à compter.

1. Geler l’index de départ, extraire les liens et associer code ou protocole à chaque essai.
2. Préclasser par code, mais ne pas traiter le nombre de symboles, d’implémentations ou de noms comme le total. Vérifier les cas ambigus au protocole et consolider à travers les horizons.
3. Publier à mesure le registre vérifiable, avec périmètre revu, borne basse et reste à arbitrer. N’annoncer un total exhaustif que si toutes les entrées de l’instantané sont examinées ou omises selon les critères explicites. Suivre les nouvelles règles séparément.
4. Retourner ensuite à la priorité demandée : nouveaux types de frontières causales et nouvelles grammaires, y compris les bougies M1 et davantage de passé. Documenter les contre-exemples et l’invariance d’un token passé à un ajout futur. Garder les autres axes, dont l’or, en appui.

Le [précédent CENSUSMAP](../../results/experiments/20261207_s3r_d1_censusmap/REPORT.md) prouve déjà que le nom et le numéro ne donnent pas l’identité ; les audits de décisions restent un diagnostic séparé.
