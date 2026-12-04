param([int]$port)
Add-Type -Path "$PSScriptRoot\lib\Microsoft.AnalysisServices.Tabular.dll"
$s = New-Object Microsoft.AnalysisServices.Tabular.Server; $s.Connect("localhost:$port")
$db = $s.Databases[0]; $m = $db.Model
[IO.File]::WriteAllText("$PSScriptRoot\multi_backup_before_port.json", [Microsoft.AnalysisServices.Tabular.JsonSerializer]::SerializeDatabase($db))
$newM = Get-Content "$PSScriptRoot\newM.json" -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($t in 'training_evaluation_eb','training_evaluation_IS') { $m.Tables[$t].Partitions[0].Source.Expression = $newM.$t }
$eb = $m.Tables['training_evaluation_eb']; $eb.Columns['sales market training feedback comments'].DataType = [Microsoft.AnalysisServices.Tabular.DataType]::String
$is = $m.Tables['training_evaluation_IS']
foreach ($pair in @(@('survey name','String'),@('CompletionDate','DateTime'))) {
  if (-not $is.Columns.Contains($pair[0])) { $c = New-Object Microsoft.AnalysisServices.Tabular.DataColumn; $c.Name=$pair[0]; $c.SourceColumn=$pair[0]; $c.DataType=[Microsoft.AnalysisServices.Tabular.DataType]::($pair[1]); $is.Columns.Add($c) } }
$bad = @(); foreach ($t in $eb,$is) { foreach ($c in $t.Columns) { if ($c.Type -eq 'Data' -and $c.SourceColumn -ne $c.Name) { $bad += "$($t.Name)[$($c.Name)] src=$($c.SourceColumn)" } } }; "sourcecol mismatches: $($bad -join '; ')"
$ops = Get-Content "$PSScriptRoot\ops.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$u=0;$cr=0
foreach ($o in $ops) {
  if ($o.op -eq 'update') { $x = $null; foreach ($t in $m.Tables) { if ($t.Measures.Contains($o.name)) { $x = $t.Measures[$o.name] } }
    $x.Expression = $o.expr; if ($o.fmt) { $x.FormatString = $o.fmt }; if ($o.desc) { $x.Description = $o.desc }; $u++ }
  else { $x = New-Object Microsoft.AnalysisServices.Tabular.Measure; $x.Name=$o.name; $x.Expression=$o.expr; if($o.fmt){$x.FormatString=$o.fmt}; if($o.desc){$x.Description=$o.desc}; if($o.folder){$x.DisplayFolder=$o.folder}; $m.Tables[$o.table].Measures.Add($x); $cr++ } }
"updated $u created $cr"
$m.SaveChanges() | Out-Null
$eb.RequestRefresh([Microsoft.AnalysisServices.Tabular.RefreshType]::Full); $is.RequestRefresh([Microsoft.AnalysisServices.Tabular.RefreshType]::Full)
$m.SaveChanges() | Out-Null
$s.Refresh($true)
$m = $s.Databases[0].Model
"rows/err:"; foreach ($t in 'training_evaluation_eb','training_evaluation_IS') { $p=$m.Tables[$t].Partitions[0]; "$t state=$($p.State) refreshed=$($p.RefreshedTime) $($p.ErrorMessage)" }
foreach ($t in $m.Tables) { foreach ($x in $t.Measures) { if ($x.State -ne 'Ready') { "MEASURE $($x.Name): $($x.State) $($x.ErrorMessage)" } }; foreach ($c in $t.Columns) { if ($c.State -ne 'Ready') { "COL $($t.Name)[$($c.Name)]: $($c.State) $($c.ErrorMessage)" } } }
$s.Disconnect()
