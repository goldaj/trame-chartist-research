# VALID · Évaluer CME par édition ne sauve pas la direction

[Rejeu du pilote J+1](../20261212_d1_cftc_micro_asof_pilot/REPORT.md), sans nouveau réglage. Le score de direction en équivalent BTC reste sous TWIN après chacun des **17 retraits d’une édition**. Écart entre −6,86 et −2,73 points. Pour le comptage brut, écart −1,96 à +0,08 point. Le témoin périmé reste également sous TWIN à chaque retrait. Ces diagnostics ne transforment pas les retraits en nouveaux jeux de validation.

En donnant le même poids à une édition quelle que soit sa longueur : Brier de l'équivalent BTC −0,001777 par rapport à TWIN (meilleur dans 9/17 éditions), mais la **correction d'intercept seule** réduit davantage l'erreur (−0,002057, également 9/17). Une édition fournit 33,75 % de la masse absolue des différences de Brier du bras pondéré ; l'amélioration probabiliste agrégée n'est donc pas propre au signal. Rien à retenir pour la direction, et pas de variante inventée à partir des retraits. Réserve fermée, pas de prix ou d'ordres.

Rejeu : ajouter à la fin de [check.py](../20261212_d1_cftc_micro_asof_pilot/check.py) avec mêmes arguments et entrées :

```python
ref=arms["TWIN"];hp=p[ev]
def ba(q,mask):
    h=q>hp;return (h[mask&yy].mean()+(~h[mask&~yy]).mean())/2
audit={}
for k in ("constant","standard","btc_unit","raw","share","lag"):
    p0=arms[k];e=(p0-yy)**2-(ref-yy)**2
    b=[float(np.mean(e[inv==i])) for i in range(len(m))]
    lo=[float(ba(p0,inv!=i)-ba(ref,inv!=i)) for i in range(len(m))]
    by=np.array([np.sum(e[inv==i]) for i in range(len(m))])
    audit[k]=dict(weeks_brier_better=int(sum(z<0 for z in b)),mean_absolute_by_week=float(np.mean(np.abs(b))),
      mean_brier=float(np.mean(e)),cluster_equal_brier=float(np.mean(b)),lo_BA=[min(lo),max(lo)],
      abs_concentration=float(np.max(abs(by))/np.sum(abs(by))))
print(json.dumps(audit,sort_keys=True))
```
