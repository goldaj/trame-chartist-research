# WORLD · La récession NBER est une étiquette rétrospective, pas un filtre en direct

Sources originales : [annonce du pic, 8 juin 2020](https://www.nber.org/news/business-cycle-dating-committee-announcement-june-8-2020) et [annonce du creux, 19 juillet 2021](https://www.nber.org/news/business-cycle-dating-committee-announcement-july-19-2021). Dates du mois de référence : février et avril 2020. Le pic trimestriel désigné est au **T4 2019**, donc ni le même mois, ni le trimestre contenant le pic mensuel. Les définitions mensuelle et trimestrielle sont à garder distinctes.

| Convention | Intervalle de jours UTC | Durée |
|---|---|---:|
| Étiquette après coup, convention quotidienne « trough » [USREC/USRECD](https://fred.stlouisfed.org/series/USREC) | 1 mars–30 avril 2020 inclus | 61 j |
| Dernier retournement **annoncé** = pic, en admettant les communiqués au lendemain UTC | 9 juin 2020–19 juillet 2021 inclus | 406 j |
| Intersection | Aucune | **0 j** |

Le second intervalle ne signifie pas « la récession continue » ; il indique seulement le type de dernier tournant daté par le Comité. Aucun classement d’un jour passé ne doit être injecté à une origine antérieure à sa publication. Le [guide NBER](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions) distingue explicitement le temps de l’économie et celui du diagnostic ; aucune heure de première réception vérifiée ici. Les dates ne permettent pas d’inférer quand les marchés ont découvert ou anticipé le régime.

**Décision WORLD :** utiliser le masque rétrospectif seulement pour décrire les résultats après coup, jamais pour définir le routeur, un échantillon de confirmation ou le réglage de la grammaire. Si utile, modéliser séparément annonce publique, âge et indicateurs contemporains tels que CFNAI/NFCI, en gardant un témoin sans NBER. Ici, deux annonces du même épisode, pas d’échantillon suffisant pour un modèle autonome, pas de fit, pas de prix, pas d’accès à la réserve. Deux exécutions identiques de ce contrôle de calendrier :

```python
from datetime import date,timedelta
def day(x): return date.fromisoformat(x)
def days(a,b): return {a+timedelta(days=i) for i in range((b-a).days)}
peak_release=day("2020-06-08")
trough_release=day("2021-07-19")
known=days(peak_release+timedelta(days=1),trough_release+timedelta(days=1))
final=days(day("2020-03-01"),day("2020-05-01"))
assert all(d>peak_release for d in known) and not (known&final)
print({"retrospective_days":len(final),"last_announced_peak_days":len(known),
       "overlap":len(known&final),"peak_first_admissible": min(known).isoformat(),
       "trough_first_admissible":(max(known)+timedelta(days=1)).isoformat()})
```
