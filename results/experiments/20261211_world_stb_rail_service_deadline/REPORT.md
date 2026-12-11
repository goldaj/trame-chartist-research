# WORLD — Fret ferroviaire : le fichier daté n’est pas l’heure de publication

Le [STB](https://www.stb.gov/reports-data/rail-service-data/) archive les fichiers de performance sous les dates **25 décembre 2019** et **1er janvier 2020**, deux mercredis fériés. La [règle d’origine, §1250.1](https://public-inspection.federalregister.gov/2016-29131.pdf#page=51), reporte la date limite de transmission au prochain jour ouvrable à **17 h Eastern**. Pour ces deux lignes, le délai de dépôt passe au 26 décembre puis 2 janvier à **22 h UTC**, +24 h face au calendrier mercredi standard. Une date limite de remise ne garantit ni la première mise en ligne ni l’impossibilité d’un dépôt anticipé.

La même règle distingue des semaines samedi→vendredi, des semaines dimanche→samedi et une mesure mensuelle. Le format archive ne suffit donc pas à garantir qu’une colonne était présente à la date du fichier, ni qu’elle décrit la même période qu’une autre. Pour une future grammaire du monde, garder `nominal_file_date`, `period_end_by_field`, `filing_deadline`, `first_public_receipt` séparés ; ce dernier reste inconnu pour cette fixture. Aucun prix ou score BTC.

[Métriques calendaires](METRICS.json).
