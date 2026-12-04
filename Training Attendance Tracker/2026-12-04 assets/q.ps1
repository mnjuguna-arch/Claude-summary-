param([int]$port,[string]$daxFile,[string]$outFile)
Add-Type -Path "$PSScriptRoot\lib\Microsoft.AnalysisServices.AdomdClient.dll"
$c = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:$port")
$c.Open()
$sb = New-Object System.Text.StringBuilder
$blocks = (Get-Content $daxFile -Raw) -split "-----"
foreach ($b in $blocks) { if ($b.Trim() -eq "") { continue }
  $cmd = $c.CreateCommand(); $cmd.CommandText = $b; $cmd.CommandTimeout = 600; $r = $cmd.ExecuteReader()
  $h = @(); for ($i=0;$i -lt $r.FieldCount;$i++){ $h += $r.GetName($i) }; [void]$sb.AppendLine(($h -join " | "))
  while ($r.Read()) { $v=@(); for ($i=0;$i -lt $r.FieldCount;$i++){ $v += [string]$r.GetValue($i) }; [void]$sb.AppendLine(($v -join " | ")) }
  $r.Close(); [void]$sb.AppendLine("=====") }
[System.IO.File]::WriteAllText($outFile, $sb.ToString(), [System.Text.Encoding]::UTF8)
$c.Close()
