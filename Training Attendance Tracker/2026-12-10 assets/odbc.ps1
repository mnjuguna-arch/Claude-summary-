param([string]$sqlFile,[string]$outFile)
$c = New-Object System.Data.Odbc.OdbcConnection("DSN=Clickhouse"); $c.Open()
$cmd = $c.CreateCommand(); $cmd.CommandText = Get-Content $sqlFile -Raw; $cmd.CommandTimeout = 600
$r = $cmd.ExecuteReader(); $sw = New-Object System.IO.StreamWriter($outFile, $false, [System.Text.Encoding]::UTF8)
$h=@(); for($i=0;$i -lt $r.FieldCount;$i++){$h+=$r.GetName($i)}; $sw.WriteLine(($h -join "`t"))
while($r.Read()){ $v=@(); for($i=0;$i -lt $r.FieldCount;$i++){ if($r.IsDBNull($i)){$v+="\N"} else {$v+=([string]$r.GetValue($i)) -replace "[`t`r`n]"," "} }; $sw.WriteLine(($v -join "`t")) }
$sw.Close(); $c.Close()
