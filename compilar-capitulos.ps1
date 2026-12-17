$ErrorActionPreference = 'Stop'
$raiz = Split-Path -Parent $MyInvocation.MyCommand.Path

Push-Location -LiteralPath $raiz
try {
    if (-not (Test-Path -LiteralPath 'main.aux') -or -not (Test-Path -LiteralPath 'main.pdf')) {
        throw 'Primero compile main.tex para disponer de las referencias del solucionario.'
    }

    $aux = Get-Content -LiteralPath 'main.aux' -Raw -Encoding UTF8
    $capitulos = Get-ChildItem -LiteralPath 'Capitulos' -Directory | Sort-Object Name

    foreach ($capitulo in $capitulos) {
        $slug = $capitulo.Name
        $destino = $capitulo.FullName
        $numero = [int]$slug.Substring(0, 2)
        $grupo = if ($numero -eq 1) { '00|01' } else { '{0:D2}' -f $numero }
        $patron = "\\newlabel\{(sol:(?:$grupo)-P\d+)\}"
        $ids = @([regex]::Matches($aux, $patron) |
            ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique)
        $alias = ($ids | ForEach-Object { "\csletcs{r@$_}{r@libro-$_}" }) -join ''
        if ($numero -eq 5) {
            $alias += '\csletcs{r@ejemplo:descriptores-traslado}{r@libro-ejemplo:descriptores-traslado}'
        }

        $documento = "\input{preambulo}\usepackage{xr-hyper}\usepackage{etoolbox}" +
            "\externaldocument[libro-]{main}[../../main.pdf]" +
            "\makeatletter$alias\makeatother" +
            "\begin{document}\mainmatter\setcounter{chapter}{$($numero - 1)}" +
            "\input{Capitulos/$slug/$slug}\backmatter\input{bibliografia}\end{document}"

        for ($pasada = 1; $pasada -le 2; $pasada++) {
            & pdflatex -quiet -interaction=nonstopmode -halt-on-error `
                "-jobname=$slug" "-output-directory=$destino" $documento *> $null
            if ($LASTEXITCODE -ne 0) {
                throw "Error al compilar $slug (pasada $pasada). Revise $destino\$slug.log"
            }
        }

        Write-Output "Compilado: $destino\$slug.pdf"
    }
}
finally {
    Pop-Location
}
