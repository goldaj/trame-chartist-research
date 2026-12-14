# Protocole J1 · Décomposer l'âge d'exécution résiduel sur quatre échantillons, pas une journée entière

Même manifest figé de 339 tentatives, empreinte 62e47123d47232bb88aad34139c9b0d0a078059ba130d76561bd6ab39a01cd25, et seulement fichiers bruts vérifiés (point structurel 238 archives, pas de cibles ni fit). Garder exactement les dates UTC ayant les quatre créneaux de 12 min avant les ancres 01/07/13/19 de la même journée, tous avant minuit. Ne pas traiter les vides hors créneaux comme du volume nul ni prétendre estimer la journée entière.

Dans la concaténation temporelle, calculer les profils LIFO extrêmes aux vrais ex æquo millisecondes. Pour chaque profil distinguer :
1. effet inter-créneaux = somme des masses résiduelles par créneau multipliées par la différence entre le barycentre du signe du solde dans ce créneau et son barycentre global sur le support échantillonné ;
2. effet dans les créneaux = somme des dates pondérées du reliquat moins les barycentres locaux pondérés par les mêmes masses.
Vérifier identité exacte (entiers mis à l'échelle et fractions). Compter dominances, oppositions du signe entre terme local et total, cas de concentration sur un seul créneau. Les extrêmes de l'âge total ne bornent pas automatiquement les composantes. Aucune hypothèse de réception, lecture d'un label, rendement, activité entre créneaux ou amélioration de modèle. Contrôle UTC local avant exécution puis contrôles du manifest, jours/heures et empreintes.
