# Vigia de render Palitoons: corre as ordens que o Claude deixa em fila\*.job
# So aceita linhas que comecam por "npx remotion " e sem ; | & > < ` $
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$fila = Join-Path $base "fila"
$rem  = Join-Path $base "remotion"
Write-Host "Vigia ativo. A ver $fila (Ctrl+C para parar)"
while ($true) {
  Get-ChildItem $fila -Filter *.job -ErrorAction SilentlyContinue | Sort-Object Name | ForEach-Object {
    $cmd = (Get-Content $_.FullName -Raw).Trim()
    $log = $_.FullName -replace '\.job$','.log'
    if ($cmd -notmatch '^npx remotion ' -or $cmd -match '[;|&><`$]') {
      "RECUSADO: $cmd" | Set-Content $log
      Rename-Item $_.FullName ($_.Name -replace '\.job$','.recusado')
    } else {
      Write-Host "A correr: $cmd"
      Push-Location $rem
      cmd /c "$cmd 2>&1" | Tee-Object -FilePath $log
      Pop-Location
      Rename-Item $_.FullName ($_.Name -replace '\.job$','.done')
    }
  }
  Start-Sleep -Seconds 2
}
