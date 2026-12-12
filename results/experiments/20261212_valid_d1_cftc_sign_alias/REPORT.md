# VALID · Le micro change sept probabilités, aucune décision

[Rejeu J+1](../20261212_d1_cftc_micro_asof_pilot/REPORT.md). Les signes « standard seul » et « équivalent BTC » sont **identiques sur les 15 éditions TRAIN**, puis différents sur **une seule des 17 éditions de suivi**. Comme la correction apprise est la même, seules les sept origines couvertes par cette édition modifient la probabilité ; écart maximal 2,11 points de probabilité, moyenne absolue 0,14 point sur 109 jours. **Aucune décision n'est différente**. Cela explique le même score de direction et le léger écart de Brier (−0,000233 pour l’équivalent BTC). Pour ce lot, ne pas compter ces deux lectures comme deux signaux directionnels distincts. Ailleurs, le signe peut tout de même diverger ; ce constat ne vaut pas pour des corrections d'amplitude à la place du signe.

Rejeu : ajouter ces lignes à la fin du [script quotidien](../20261212_d1_cftc_micro_asof_pilot/check.py) avec les mêmes arguments et les mêmes entrées :

```python
delta=arms["standard"]-arms["btc_unit"]
z=(s[:,0]!=s[:,1])
def cnt(m):return [int(sum(z&m)),len(np.unique(idx[z&m]))]
print(json.dumps(dict(train=cnt(train),monitor=cnt(ev),calls=int(sum((arms["standard"]>p[ev])!=(arms["btc_unit"]>p[ev]))),
    probs=int(sum(abs(delta)>1e-14)),mae=float(np.mean(abs(delta))),maximum=float(np.max(abs(delta))),score_delta=out["btc_unit"]["brier"]-out["standard"]["brier"])))
```

Pas de nouveau fit ni de score validé, pas de réserve ni ordre. Aucun résultat individuel publié.
