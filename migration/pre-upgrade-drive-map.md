# Pre-Upgrade Drive Map

Complete this document **before** removing parts from the current PC. It is
intentionally a high-level description, not a complete file listing.

Do not record product keys, serial numbers, MAC addresses, IP addresses,
account details, passwords, or sensitive file contents.

## Drive summary

| Drive/model | Capacity | Current letter | Main role | Important to copy? |
|---|---:|---|---|---|
| Samsung 870 EVO | 1 TB |  |  |  |
| Samsung 850 Pro | 512 GB |  |  |  |
| Samsung 840 Pro | 512 GB |  |  |  |
| HDD/USB storage |  |  |  |  |

## Drive details

### Samsung 870 EVO — 1 TB

- Current drive letter:
- Windows/boot drive:
- Broad contents:
- Important folders or files:
- Must copy before reuse:

### Samsung 850 Pro — 512 GB

- Current drive letter:
- Windows/boot drive:
- Broad contents:
- Important folders or files:
- Must copy before reuse:

### Samsung 840 Pro — 512 GB

- Current drive letter:
- Windows/boot drive:
- Broad contents:
- Important folders or files:
- Must copy before reuse:

### HDD/USB storage

- Device/model:
- Capacity:
- Current drive letter:
- Broad contents:
- Important folders or files:
- Must copy before reuse:

## Suggested capture commands

Run these on the current PC and save the output somewhere accessible before
starting the build:

```powershell
Get-Volume |
    Where-Object DriveLetter |
    Select-Object DriveLetter, FileSystemLabel, FileSystem, Size, SizeRemaining

Get-PhysicalDisk |
    Select-Object FriendlyName, MediaType, Size, HealthStatus
```

For each drive, record only its top-level folders:

```powershell
Get-ChildItem C:\ -Directory -Force |
    Select-Object Name
```

Replace `C:\` with each drive letter. Use the results to fill in the broad
contents above rather than copying a full directory listing.

## Optional content summary

To get a better sense of what each drive contains, run this function once,
then call it with each drive letter. It reports approximate sizes and file
counts for top-level folders without changing anything.

```powershell
function Show-DriveContentSummary {
    param([Parameter(Mandatory)][string]$Path)

    Write-Host "`n=== $Path ===" -ForegroundColor Cyan

    Get-ChildItem -LiteralPath $Path -Directory -Force -ErrorAction Continue |
        ForEach-Object {
            $folder = $_
            $files = @(Get-ChildItem -LiteralPath $folder.FullName -File -Recurse -Force -ErrorAction SilentlyContinue)
            [pscustomobject]@{
                Folder = $folder.Name
                SizeGB = [math]::Round((($files | Measure-Object Length -Sum).Sum / 1GB), 2)
                Files  = $files.Count
            }
        } |
        Sort-Object SizeGB -Descending |
        Format-Table -AutoSize

    Write-Host "Files in drive root:" -ForegroundColor Yellow
    Get-ChildItem -LiteralPath $Path -File -Force -ErrorAction Continue |
        Select-Object Name, Length, LastWriteTime |
        Format-Table -AutoSize
}

Show-DriveContentSummary 'C:\'
Show-DriveContentSummary 'D:\'
Show-DriveContentSummary 'E:\'
```

Replace the example drive letters with the actual letters shown by
`Get-Volume`. Access-denied messages are expected for some protected folders;
an inaccessible folder should be recorded as **not inspected**, not as empty.
Do not paste the full output into this repository if folder names reveal
private information. Record only broad categories such as documents, photos,
games, projects, installers, backups, or media.

## Before disassembly

- Confirm important documents, photos, projects, installers, and save files
  have another copy.
- Keep the old Windows drive intact until the new Windows installation is
  activated and the required files are verified.
- Label each removed drive with its model and former drive letter.
