# Cycle 52 · CUSHION : le choc a-t-il été absorbé avant la clôture ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/9d6f125c7995d961c79781db6a0269a6bb61f456/research/s3r_exotic/PROTOCOL_52_CUSHION.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un token encode le choc majeur, son âge et les suites déjà observées à trois échelles. Le témoin temporel garde le choc, son âge et le mouvement cumulé après le choc, mais inverse la séquence de récupération.

| Année | Ancre | PIVOT | CUSHION seul | PIVOT + CUSHION | Suites inversées | Choc seul |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,51 % | 53,70 % | 53,73 % | 53,53 % |
| 2018 | 56,66 % | 57,23 % | 57,20 % | 57,19 % | 56,98 % | 57,22 % |
| 2019 | 55,60 % | 57,19 % | 56,61 % | 57,27 % | 57,31 % | 57,09 % |
| 2020 | 56,00 % | 56,58 % | 56,18 % | 56,91 % | 56,86 % | 56,58 % |
| 2021 | 53,63 % | 53,55 % | 53,60 % | 53,58 % | 53,59 % | 53,47 % |
| Regroupé | 55,01 % | 55,54 % | 55,36 % | 55,68 % | 55,64 % | 55,52 % |

**Piste, pas d'attribution au trajet.** À 55,68 %, on gagne ponctuellement +0,13 pp contre PIVOT (IC95 apparié [−0,03 ; +0,31]) et +0,15 pp contre le choc et son âge seuls, quatre années sur cinq. Mais l'avance sur le témoin qui inverse les suites n'est que de +0,03 pp, deux années sur cinq. Le seuil d'attribution préétabli ne passe pas : l'effet pourrait tenir au dernier mouvement cumulé, sans bénéfice démontré de sa chronologie. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : orientation, égalité d'amplitude départagée par le choc récent, prix futur, cas nul, masque, parité avec ORIEL, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.cushion --out exotic52`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** isoler la part du choc encore présente à la clôture et vérifier si une mesure plus compacte suffit, avec la taille du choc et son âge fixés dans tous les bras.
