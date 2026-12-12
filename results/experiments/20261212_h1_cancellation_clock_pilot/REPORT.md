# H1 — L'horloge de contre-mouvement ne bat pas CUT

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 35 040 heures cibles BTC/USD Bitstamp 2018–21, toutes couvertes. CUT sur **ces dates** (2017 disponible uniquement pour l'ajustement du correcteur) : **56,282 %** de précision équilibrée.

| Bras sur la même cohorte | Précision équilibrée | Brier | Δ CUT et IC 95 % apparié mensuel (points) |
|---|---:|---:|---:|
| CUT gelé | 56,282 % | 0,244899 | — |
| Contexte seul des bougies 5 min | 55,761 % | 0,245741 | −0,521 [−0,926 ; −0,169] |
| Horloge de variation absolue | 55,480 % | 0,246264 | −0,802 [−1,373 ; −0,312] |
| Horloge de contre-mouvement | 55,712 % | 0,245881 | −0,570 [−1,045 ; −0,176] |
| Contrôle d'ordre inversé | 55,679 % | 0,245872 | −0,603 [−1,101 ; −0,193] |

Contre-mouvement vs contexte : −0,049 pt [−0,228 ; +0,111]. Par année, clôtures 2018→21 : **55,509 / 57,186 / 56,910 / 53,727 %**, CUT **57,288 / 57,282 / 56,830 / 53,807 %**. 1 182 erreurs réparées contre 1 345 ajoutées ; 2 127 heures sans frontière (**6,07 %**) restent évaluées. Écart absolu moyen des comptes cumulés d'événements à chaque créneau : 2,848 entre les deux horloges. Changer les frontières est réel ; le gain de direction ne l'est pas. Le contrôle variation n'apparie pas le budget de frontières ; on ne déduit pas la supériorité du parseur sur ce seul bras. Pas de retouche fondée sur ces scores ; l'expérience ne tranche ni pour un flux transactionnel distinct ni pour un autre réglage.

Rejouer au répertoire des entrées gelées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py` (NumPy 2.3.5, pandas 2.2.3). Le code imprime les empreintes des fichiers compressés et tous les agrégats. Entrées année 2017→21 (SHA-256) : `4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e`, `5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822`, `0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c`, `cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532`, `3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70`. Le parseur vectorisé reproduit contenus, états ouverts et comptes préfixes des deux parseurs indépendants sur les 1 024 chemins de la fixture. Aucune réserve ni ligne individuelle publiée.