# Composition COUNT sur trois autres actifs

[Protocole](PROTOCOL.md) gelé au commit 2387800faaa54ad14f0c0f10f1063e7c23de5386, 21 fits et 63 rejeux. Premier lancement interrompu sans sortie de métriques (masquage du nom de variable de cohorte par longueur de segment bootstrap) ; correction de nom seulement, même protocole et graines, deuxième PASS. 16 hashes, même calendrier BTC. BA en %.

| Cible/fenêtre | N | LAST | FULL | OLD | NEW | MIX-EVEN | MIX-ODD | RANDOM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ETH 2020–2021 | 731 | 55.271 | 55.506 | 57.591 | 53.173 | 53.226 | 57.828 | 57.302 |
| ETH 2020–2020 | 366 | 55.730 | 55.848 | 57.042 | 55.423 | 55.482 | 57.947 | 56.866 |
| ETH 2021–2021 | 365 | 54.810 | 55.163 | 58.139 | 50.912 | 50.959 | 57.707 | 57.739 |
| XRP 2020–2021 | 731 | 56.684 | 57.538 | 57.716 | 56.506 | 54.735 | 57.591 | 57.538 |
| XRP 2020–2020 | 366 | 58.814 | 60.421 | 59.573 | 59.663 | 58.009 | 60.549 | 60.421 |
| XRP 2021–2021 | 365 | 54.600 | 54.658 | 55.912 | 53.346 | 51.484 | 54.619 | 54.658 |
| LTC 2020–2021 | 731 | 53.245 | 51.533 | 54.710 | 49.690 | 51.986 | 50.932 | 53.643 |
| LTC 2020–2020 | 366 | 55.844 | 55.584 | 57.345 | 52.963 | 56.109 | 54.823 | 55.726 |
| LTC 2021–2021 | 365 | 50.649 | 47.466 | 52.044 | 46.380 | 47.843 | 47.029 | 51.531 |

Sur 2020/21, OLD dépasse descriptivement NEW pour ETH (57,591 vs53,173), XRP (57,716 vs56,506) et LTC (54,710 vs49,690), également comme BTC. Le mélange n'est pas systématiquement meilleur. ETH MIX-ODD 57,828 % vs FULL55,506 %, borne +1,155 pp et vs LAST55,271 %, borne +0,924 pp, gains descriptifs également dans les deux sous-fenêtres. Mais MIX-EVEN 53,226 %, différence 4,602 pp à composition temporelle et taille identiques. LTC OLD 54,710 vs FULL51,533, borne +1,246 pp vs FULL, +0,399 vs LAST ; bornes vs LAST négatives séparément par année. XRP 60+ nominal 2020 puis sous 56 en 2021, aucune borne positive démontrée vs LAST. Toutes ces dates sont déjà explorées, l'expérience compare des menus puis des cibles ; ni transport confirmatoire ni sélection de MIX-ODD. La stabilité varie même à calendrier et effectif identiques. [Agrégats](metrics.json), [code](run.py), pas de réserve ni promotion.
