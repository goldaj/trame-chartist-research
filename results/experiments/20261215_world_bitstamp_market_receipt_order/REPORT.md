# WORLD — Même bougie dans les deux ordres, mais des prix de frontière ex æquo

Sur **86 306 transactions reçues dans le délai** des 69 heures intérieures Bitstamp, aucune inversion stricte d'horodatage marché n’apparaît entre deux transactions adjacentes rangées par réception. Les deux ordres donnent le même OHLCV et la même direction d'ouverture à clôture partout ; les deux OHLC correspondent à la référence sur 69/69.

Cela ne suffit pas pour reproduire une bougie avec un export qui perd l’ordre des lignes. **5 ouvertures et 7 clôtures** avaient des transactions de prix différents partageant l'horodatage marché frontière. Le départage par ordre du fichier conserve ici la référence. Un réassemblage qui ne garde que l’horodatage marché n’a pas cette garantie. Les fenêtres sont fixées en temps marché, pas en temps de réception ; le test ne couvre ni minuit, ni d'autres périodes ou places, ni la réception TRAME. La fixture fait bien changer le sens et conserve extrêmes et volume lorsqu'une arrivée est artificiellement inversée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Aucun score prévisionnel, donnée brute ou changement de source.
