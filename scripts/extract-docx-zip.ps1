<#
.SYNOPSIS
    Extract text from .docx files by treating them as ZIP archives

.DESCRIPTION
    This script extracts text from Word documents (.docx) by parsing
    the XML structure within the ZIP archive. No external dependencies required.
#>

param(
    [Parameter(Mandatory=$true)]
    [string]$DocxPath,
    
    [Parameter(Mandatory=$false)]
    [string]$OutputPath
)

$DocxPath = Resolve-Path $DocxPath -ErrorAction Stop

if (-not (Test-Path $DocxPath)) {
    Write-Error "File not found: $DocxPath"
    exit 1
}

if ([string]::IsNullOrEmpty($OutputPath)) {
    $OutputPath = [System.IO.Path]::ChangeExtension($DocxPath, ".txt")
}

try {
    # Create a temporary directory for extraction
    $tempDir = Join-Path $env:TEMP "docx_extract_$(Get-Random)"
    New-Item -Path $tempDir -ItemType Directory -Force | Out-Null
    
    try {
        # Extract the ZIP file
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        [System.IO.Compression.ZipFile]::ExtractToDirectory($DocxPath, $tempDir)
        
        # Read the document.xml file
        $xmlPath = Join-Path $tempDir "word\document.xml"
        
        if (-not (Test-Path $xmlPath)) {
            Write-Error "document.xml not found in the .docx file"
            exit 1
        }
        
        # Load and parse XML
        [xml]$xmlDoc = Get-Content $xmlPath
        
        # Define namespace
        $ns = @{ w = "http://schemas.openxmlformats.org/wordprocessingml/2006/main" }
        
        # Extract all text elements
        $textElements = Select-Xml -Xml $xmlDoc -XPath "//w:t" -Namespace $ns
        
        # Combine text
        $text = ""
        foreach ($elem in $textElements) {
            if ($elem.Node.InnerText) {
                $text += $elem.Node.InnerText
            }
        }
        
        # Write to output file
        $text | Out-File -FilePath $OutputPath -Encoding UTF8
        
        Write-Host "Successfully extracted text: $DocxPath -> $OutputPath"
        Write-Host "Extracted $($text.Length) characters"
        
    } finally {
        # Clean up temporary directory
        if (Test-Path $tempDir) {
            Remove-Item -Path $tempDir -Recurse -Force
        }
    }
    
    exit 0
    
} catch {
    Write-Error "Error extracting text: $_"
    
    # Clean up temporary directory if error occurred
    if (Test-Path $tempDir) {
        Remove-Item -Path $tempDir -Recurse -Force -ErrorAction SilentlyContinue
    }
    
    exit 1
}
