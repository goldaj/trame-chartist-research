$ErrorActionPreference='Stop'
$rates=@{}
foreach($r in @('sofr','bgcr')) {
  $u="https://markets.newyorkfed.org/api/rates/secured/$r/search.json?startDate=2020-01-01&endDate=2021-12-31&type=rate"
  $x=Invoke-RestMethod -TimeoutSec 10 -Uri $u
  $rates[$r]=@{}
  foreach($p in $x.refRates) {
    if($rates[$r].ContainsKey($p.effectiveDate)){throw 'duplicate date'}
    $rates[$r][$p.effectiveDate]=$p
  }
}
function Read-Rate($series, $field) {
  $raw = $series.$field
  $value = 0.0
  if ($null -eq $raw -or -not [double]::TryParse([string]$raw,[Globalization.NumberStyles]::Float,[Globalization.CultureInfo]::InvariantCulture,[ref]$value)) { return $null }
  return $value
}
$cuts=@(@('2020-01-01','2020-12-31'),@('2021-01-01','2021-06-16'),@('2021-06-17','2021-09-22'),@('2021-09-23','2021-12-31'))
foreach($c in $cuts) {
  $keys=@($rates.sofr.Keys | Where-Object {$_ -ge $c[0] -and $_ -le $c[1]} | Sort-Object)
  $missing = @()
  $rows=@(foreach($k in $keys) {
    $a=$rates.sofr[$k]; $b=$rates.bgcr[$k]
    $z = @{}
    foreach($f in @('percentRate','percentPercentile1','percentPercentile25','percentPercentile75','percentPercentile99')) {
      $z["a"+$f]=Read-Rate $a $f
      $z["b"+$f]=Read-Rate $b $f
    }
    if ((@($z.Values | Where-Object { $null -eq $_ }).Count -ne 0)) { $missing += $k; continue }
    [pscustomobject]@{
      med=[math]::Round(100*($z.apercentRate-$z.bpercentRate))
      tail=[math]::Round(100*(($z.apercentPercentile99-$z.apercentPercentile1)-($z.bpercentPercentile99-$z.bpercentPercentile1)))
      iqr=[math]::Round(100*(($z.apercentPercentile75-$z.apercentPercentile25)-($z.bpercentPercentile75-$z.bpercentPercentile25)))
    }
  })
  [pscustomobject]@{
    start=$c[0];end=$c[1];matched=$keys.Count;complete=$rows.Count;missing=($missing -join ',')
    medianNonzero=@($rows|Where-Object med -ne 0).Count
    flatWithTail=@($rows|Where-Object {$_.med -eq 0 -and $_.tail -ne 0}).Count
    tailPos=@($rows|Where-Object tail -gt 0).Count;tailNeg=@($rows|Where-Object tail -lt 0).Count
    iqrPos=@($rows|Where-Object iqr -gt 0).Count;iqrNeg=@($rows|Where-Object iqr -lt 0).Count
    tailRange=@(($rows.tail|Measure-Object -Minimum).Minimum,($rows.tail|Measure-Object -Maximum).Maximum)
  } | ConvertTo-Json -Compress
}