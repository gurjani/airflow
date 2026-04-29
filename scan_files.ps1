$testDir = "C:\Users\gkitoshvili\test"

if (-not (Test-Path $testDir)) {
    Write-Host "Test directory not found: $testDir"
    exit
}

Write-Host "Scanning: $testDir"
Write-Host ("-" * 50)

$files = Get-ChildItem -Path $testDir -Recurse -File
if ($files.Count -eq 0) {
    Write-Host "No files found."
    exit
}

$extensions = @{}
foreach ($file in $files) {
    $ext = [System.IO.Path]::GetExtension($file.Name).ToLower()
    if ([string]::IsNullOrEmpty($ext)) { $ext = "(no ext)" }
    if ($extensions.ContainsKey($ext)) {
        $extensions[$ext]++
    } else {
        $extensions[$ext] = 1
    }
}

Write-Host "Found $($files.Count) files total"
Write-Host "Extensions summary:"
$extensions.GetEnumerator() | Sort-Object Value -Descending | ForEach-Object {
    Write-Host "  $($_.Key): $($_.Value)"
}

Write-Host ("-" * 50)
Write-Host "Files list:"
$files | Sort-Object Name | ForEach-Object {
    $sizeMB = [math]::Round($_.Length / 1MB, 2)
    $ext = [System.IO.Path]::GetExtension($_.Name)
    Write-Host "  $($_.Name) ($ext) $sizeMB MB"
}
