# D1-272 KRAKENBLOCK — chevauchement à la frontière des pages

[Protocole](../../../research/s3r_d1/PROTOCOL_272_KRAKENBLOCK.md) · [Code](../../../research/s3r_d1/krakenblock_d1_272.py) · [Mesures](metrics.json)

La première page en cache compte 1 000 lignes. Page 2 reçue en 66 808 octets, puis arrêt : le premier enregistrement de cette page est identique au dernier de la précédente (un seul identifiant commun, aucun doublon interne, ordre monotone et curseur croissant dans le diagnostic hors réseau). Le protocole exigeait l’unicité inter-pages sans exception ; **bloc non qualifié**, aucune comparaison de signes ni page 3 acquise. Deux relectures identiques.

Pour un autre protocole, prévoir explicitement une frontière inclusive : enlever uniquement une ligne exactement identique à la frontière, refuser les autres recouvrements ou régressions et répéter la comparaison. Cela ne justifie pas une campagne dense à lui seul. Aucun modèle, cible ou réserve.
