<#
.SYNOPSIS
    Convert .docx files to markdown format using Word COM automation

.DESCRIPTION
    This script converts Word documents (.docx) to markdown format (.md)
    using Microsoft Word's COM automation. Requires Microsoft Word to be installed.

.PARAMETER DocxPath
    Path to the .docx file to convert

.PARAMETER OutputPath
    Optional output path. If not provided, uses same name with .md extension

.EXAMPLE
    .\convert-docx.ps1 -DocxPath "document.docx"
    
.EXAMPLE
    .\convert-docx.ps1 -DocxPath "document.docx" -OutputPath "output.md"
#>

param(
    [Parameter(Mandatory=$true)]
    [string]$DocxPath,
    
    [Parameter(Mandatory=$false)]
    [string]$OutputPath
)

# Resolve full paths
$DocxPath = Resolve-Path $DocxPath -ErrorAction Stop

if (-not (Test-Path $DocxPath)) {
    Write-Error "File not found: $DocxPath"
    exit 1
}

if ([string]::IsNullOrEmpty($OutputPath)) {
    $OutputPath = [System.IO.Path]::ChangeExtension($DocxPath, ".md")
}

try {
    # Create Word application object
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    
    # Open the document
    $doc = $word.Documents.Open($DocxPath.FullName)
    
    # Extract text content
    $content = @()
    
    if ($doc.Paragraphs.Count -gt 0) {
        foreach ($para in $doc.Paragraphs) {
            try {
                $text = $para.Range.Text.Trim()
                if ($text -ne "") {
                    # Check for heading styles
                    $style = $para.Style.NameLocal
                    
                    if ($style -match "Heading 1") {
                        $content += "# $text"
                    } elseif ($style -match "Heading 2") {
                        $content += "## $text"
                    } elseif ($style -match "Heading 3") {
                        $content += "### $text"
                    } elseif ($style -match "Heading 4") {
                        $content += "#### $text"
                    } elseif ($style -match "Heading 5") {
                        $content += "##### $text"
                    } elseif ($style -match "Heading 6") {
                        $content += "###### $text"
                    } else {
                        $content += $text
                    }
                } else {
                    $content += ""
                }
            } catch {
                # Skip problematic paragraphs
                continue
            }
        }
    }
    
    # Handle tables
    if ($doc.Tables.Count -gt 0) {
        foreach ($table in $doc.Tables) {
            $content += ""
            try {
                for ($i = 1; $i -le $table.Rows.Count; $i++) {
                    $rowText = @()
                    for ($j = 1; $j -le $table.Columns.Count; $j++) {
                        try {
                            $cellText = $table.Cell($i, $j).Range.Text.Trim()
                            $rowText += $cellText
                        } catch {
                            $rowText += ""
                        }
                    }
                    $rowString = $rowText -join " | "
                    
                    if ($i -eq 1) {
                        $content += "| $rowString |"
                        $separator = @()
                        for ($k = 0; $k -lt $table.Columns.Count; $k++) {
                            $separator += "---"
                        }
                        $content += "| " + ($separator -join " | ") + " |"
                    } else {
                        $content += "| $rowString |"
                    }
                }
                $content += ""
            } catch {
                # Skip problematic tables
                continue
            }
        }
    }
    
    # Close document without saving
    $doc.Close($false)
    
    # Quit Word application
    $word.Quit()
    
    # Release COM objects
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($doc) | Out-Null
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
    
    # Write to output file
    $content -join "`r`n" | Out-File -FilePath $OutputPath -Encoding UTF8
    
    Write-Host "Successfully converted: $DocxPath -> $OutputPath"
    exit 0
    
} catch {
    Write-Error "Error converting document: $_"
    
    # Clean up COM objects if error occurred
    if ($doc) { $doc.Close($false) }
    if ($word) { $word.Quit() }
    
    exit 1
}
