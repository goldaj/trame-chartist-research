# Couverture SOMA : plafond J+1 du pilote seulement

[Protocole](PROTOCOL.md) · [Code](check.py). Dix réponses officielles épinglées ; 47 enchères admissibles. Rejoué sur les **1 826** cibles de comparaison Bitstamp UTC réellement clôturées, avant 2022. L'empreinte de la cohorte historique figure dans le code. **TWIN : 54,521 %** de précision équilibrée.

| Bras | Jours appariés | Erreurs TWIN corrigeables (hausses / autres) | Plafond sur les 1 826 jours |
|---|---:|---:|---:|
| Annonce de moins de 24 h | 47 | 16 / 9 | 55,868 % |
| Jusqu'au début du jour local de maturité | 66 | 21 / 12 | 56,300 % |
| Maturité, avec rationnement | 53 | 18 / 9 | 55,970 % |

Ces chiffres supposent un oracle qui connaît déjà la vraie direction et corrige 100 % des erreurs dans le masque. Aucun modèle n'a été testé. Même dans ce cas idéal l'échantillon actuel ne peut pas porter TWIN à 60 % ; l'archive entière ou une fusion indépendante restent des pistes distinctes. Les jours prolongés par la maturité ne constituent pas de nouvelles annonces. Aucune réserve 2022–26 ni donnée par origine publiée.
