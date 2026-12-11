# Dictionnaire : un chevauchement n’implique pas encore deux décodages

Sur **65 536** mots, 35 456 ont un chevauchement des préfixes et 19 328 deviennent ambigus. **4 748 (7,24 %)** ferment selon la règle complète : la lecture reste unique malgré un chevauchement, puis un nouveau mot rend deux lectures possibles. Le premier échec a lieu après six lettres (896 cas) ou huit (3 852).

Par exemple, `{00,001}` reste décodable de façon unique malgré le préfixe partagé. Ajouter `000` crée `000000`, lisible comme trois fois `00` ou deux fois `000`. Ce test regarde l’identifiabilité du découpage, pas le coût de compression ou la prévisibilité du prochain token. Le contrôle par un second automate précède le rejeu marché. Aucun score BTC.