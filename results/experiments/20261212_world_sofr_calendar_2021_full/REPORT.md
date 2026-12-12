# Monde : SOFR 2021 complet, deux exceptions d'horloge
250 éditions, 248 admissibles avant 2022 avec garde post-révision. Les 62 éditions T4 reproduisent chaque champ de l'extrait déjà épinglé. Les quantiles du 5 août sont indisponibles (`NA`), taux médian disponible ; deux transitions exclues sans raccord. Aucun flag moderne de révision.

Le [calendrier SIFMA initial](https://www.sifma.org/wp-content/uploads/2020/12/SIFMA-2021-Outlook-FINAL.pdf#page=66) donne une journée écourtée le Vendredi saint, mais la [décision NY Fed du 3 mars](https://www.newyorkfed.org/markets/opolicy/operating_policy_210303a) signifie pas de publication repo ce jour ni pour ce jour : absence confirmée. Pour Juneteenth, la [décision NY Fed du 17 juin](https://www.newyorkfed.org/markets/opolicy/operating_policy_210617) maintient la séance du 18 juin : édition présente. Un calendrier fédéral générique inverse donc potentiellement l'une de ces décisions. 10 éditions auraient un lendemain naïf trop précoce ; gardes calculées, pas un journal horaire de diffusion.

| Trimestre | Transitions totales / quantiles complets | Médiane varie | Queue varie | IQR varie |
|---|---:|---:|---:|---:|
| T1 | 60/60 | 30 | 30 | 31 |
| T2 | 63/63 | 1 | 1 | 23 |
| T3 | 64/62 | 0 | 0 | 22 |
| T4 | 62/62 | 6 | 11 | 25 |

La dispersion reste une variation indépendante de la médiane au sens descriptif, notamment T3. C'est un lot de réplication disponible, pas une preuve prédictive. Téléchargement [API officielle](https://markets.newyorkfed.org/static/docs/markets-api.html) borné, première sonde expirée et relance réussie ; rejouer `python check.py sofr.json` (placer `sofrQ4.json` à côté pour contrôle T4). Aucune réserve ni cible lue.
