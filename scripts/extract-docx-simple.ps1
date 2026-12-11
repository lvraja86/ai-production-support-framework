<#
.SYNOPSIS
    Simple text extraction from .docx files using Word COM automation

.DESCRIPTION
    This script extracts plain text from Word documents (.docx)
    using Microsoft Word's COM automation. Requires Microsoft Word to be installed.
#>

param(
    [Parameter(Mandatory=$true)]
    [string]$DocxPath
)

$DocxPath = Resolve-Path $DocxPath -ErrorAction Stop

if (-not (Test-Path $DocxPath)) {
    Write-Error "File not found: $DocxPath"
    exit 1
}

try {
    Write-Host "Attempting to open: $DocxPath"
    
    # Create Word application object
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    
    Write-Host "Word application created"
    
    # Open the document with error handling
    try {
        $doc = $word.Documents.Open($DocxPath.FullName)
        Write-Host "Document opened successfully"
    } catch {
        Write-Error "Failed to open document: $_"
        $word.Quit()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
        exit 1
    }
    
    # Extract all text
    $text = $doc.Content.Text
    
    Write-Host "Text extracted, length: $($text.Length)"
    
    # Close document without saving
    $doc.Close($false)
    
    # Quit Word application
    $word.Quit()
    
    # Release COM objects
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($doc) | Out-Null
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
    
    # Output the text
    Write-Output $text
    
} catch {
    Write-Error "Error: $_"
    Write-Error "Stack trace: $($_.ScriptStackTrace)"
    
    # Clean up COM objects if error occurred
    if ($doc) { try { $doc.Close($false) } catch {} }
    if ($word) { try { $word.Quit() } catch {} }
    
    exit 1
}
