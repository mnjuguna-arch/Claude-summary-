param([int]$port,[string]$out)
Add-Type -Path "$PSScriptRoot\lib\Microsoft.AnalysisServices.Tabular.dll"
$s = New-Object Microsoft.AnalysisServices.Tabular.Server; $s.Connect("localhost:$port")
$m = $s.Databases[0].Model
$o = @{ measures=@(); columns=@(); partitions=@(); rels=@() }
foreach ($t in $m.Tables) {
  foreach ($x in $t.Measures) { $o.measures += [pscustomobject]@{table=$t.Name;name=$x.Name;expr=$x.Expression;fmt=$x.FormatString;folder=$x.DisplayFolder;desc=$x.Description;state=[string]$x.State;err=$x.ErrorMessage} }
  foreach ($c in $t.Columns) { $o.columns += [pscustomobject]@{table=$t.Name;name=$c.Name;type=[string]$c.Type;dt=[string]$c.DataType;expr=$(if($c.Type -eq 'Calculated'){$c.Expression}else{$null})} }
  foreach ($p in $t.Partitions) { $o.partitions += [pscustomobject]@{table=$t.Name;name=$p.Name;src=$(try{$p.Source.Expression}catch{$null});refreshed=[string]$p.RefreshedTime} }
}
foreach ($r in $m.Relationships) { $o.rels += "$($r.FromTable.Name)[$($r.FromColumn.Name)] -> $($r.ToTable.Name)[$($r.ToColumn.Name)] active=$($r.IsActive)" }
$o | ConvertTo-Json -Depth 5 | Out-File -Encoding utf8 $out
$s.Disconnect()
