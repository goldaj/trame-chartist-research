# GRAM · Contrat de clôture UTC
Pour une fenêtre qui finit à B, conserver les clôtures jusqu'à B inclus. Un jour UTC complet a ses clôtures H1 de 01:00 à 00:00 le lendemain. Une bougie indexée à la clôture 00:00 n'est pas la première bougie du jour.

Sur 1 440 bougies synthétiques, agréger M1→H1 ou M1→M5→H1 donne exactement le même OHLCV. Un pic dans la minute suivant une frontière ne change pas la bougie qui se termine avant lui. Un trou ou l'absence de dernière clôture masque la fenêtre ; doublons, ordre inversé et timestamps hors grille sont refusés. Deux jours de changement d'heure conservent 24 heures en UTC. Ce contrat n'essaie pas de deviner les heures d'un marché fermé ou d’imputer les trous.

Code et tests : `PYTHONPATH=. python research/trame_parallel/gram_close_contract.py`. Deux répétitions identiques. Aucun entraînement de prix.
