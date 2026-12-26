# Vérifier la parité des scores et préserver deux transcriptions gelées

Base de comparaison sur `main` au commit `de6dd8e1a0ceddca022bf4c580cc4c50ee17f76b`. Le 26 décembre 2026, capacité `ai-ensemble-calibration`, `ai-paired-block-uncertainty` vérifiée sur Agent Toolkit 0.11.3 au commit `e5041c177f31f4f46d03eabd664e2c9ba9bf826f`. Contrôle local facultatif avec Git et un clone privé autorisé. Aucun accès privé requis dans la CI publique.

## Reproduire depuis la racine

```powershell
$env:AGENT_TOOLKIT_DIR = 'D:\chemin\agent-toolkit'
python -B tools/check_source_syntax.py
python -B -m unittest research.benchmark_synthetic.test_bootstrap research.p1b0_numerics.test_calibration -q
python -B tools/check_toolkit.py
```

Dix tests historiques, trois intervalles, trois cas CRPS et ensemble, un cas Monte-Carlo et un rejet non fini. La CI historique échouait sur deux transcriptions invalides déjà remplacées par leurs v2. Les originaux conservent leurs chemins et leurs empreintes. Vérification stricte des deux échecs connus, compilation de tous les autres modules. Tests locaux ciblés sous Python 3.11.1 avec NumPy 2.3.5 et SciPy 1.17.0, CI sur Python 3.12. Les égalités sont exactes sur les valeurs synthétiques après renommage de crps_price_units en crps_native_units. Les deux messages d’avertissement Monte-Carlo sont exigés, leur texte n’est pas comparé. Les trois sources correspondent aux blobs historiques. Pas de données de marché, d’accès à la réserve ou de campagne. Voir [le protocole](docs/TESTING.md).

## Maintenance

Le profil reste dans ce dépôt. Aucun changement de l’outil générique. Conserver les deux commandes, vérifier le catalogue, les tests et les écarts avant un changement de SHA. Aucune synchronisation automatique. Pour retirer uniquement la comparaison facultative, enlever tools/check_toolkit.py et ses références. La réversion intégrale rétablirait l’échec de compilation historique.
