# Pre-Upgrade Drive Map

Complete this document **before** removing parts from the current PC. It is
intentionally a high-level description, not a complete file listing.

Inventory captured from the current machine on **2026-12-05**.

Do not record product keys, serial numbers, MAC addresses, IP addresses,
account details, passwords, or sensitive file contents.

## Drive summary

| Drive/model | Capacity | Current letter | Observed main role | Important to copy? |
|---|---:|---|---|---|
| Samsung 870 EVO 1TB | 931.51 GB | C: | Windows system, applications, user profile | Yes |
| Samsung 850 PRO 512GB | 476.94 GB | E: | Windows/application files and Steam library | Verify |
| Samsung 840 PRO 512GB | 476.94 GB | S: | Streaming recordings and assets | Yes |
| ST33000651AS | 2.79 TB | F: | Personal files, photography, work, and projects | Yes |
| ST8000DX001-3GK101 | 7.45 TB | G: | Games, Portal SDK, and 870 image | Verify |

## Drive details

### Samsung 870 EVO — 1 TB

- Current drive letter: `C:`
- Windows/boot drive: Yes; also contains the active user profile
- Approximate free space: 418.16 GB
- Broad contents: Windows, installed applications, user data, XboxGames, and
  an LDPlayer installation
- Largest areas: `Users` (309.48 GB), `Program Files` (63.83 GB), `Windows`
  (50.90 GB), `ProgramData` (49.96 GB)
- Must copy before reuse: Important files under `Users`

### Samsung 850 Pro — 512 GB

- Current drive letter: `E:`
- Windows/boot drive: No; contains another Windows installation
- Approximate free space: 369.47 GB
- Broad contents: `SteamLibrary`, Windows/application files, and `work-code`
- Largest areas: `SteamLibrary` (42.99 GB), `Windows` (12.36 GB),
  `Users` (6.83 GB)
- Must copy before reuse: `work-code` and any required Steam data

### Samsung 840 Pro — 512 GB

- Current drive letter: `S:`
- Windows/boot drive: No
- Approximate free space: 444.73 GB
- Broad contents: streaming recordings, OBS/Elgato assets, Stream Deck
  macros, and exported media
- Largest areas: `steam-recording` (10.53 GB), `wtfm` (10.00 GB),
  `chaturbate` (3.53 GB), `obs-video` (2.75 GB)
- Must copy before reuse: Recordings, assets, macros, and any needed exports

### ST33000651AS — 2.79 TB

- Current drive letter: `F:`
- Approximate free space: 2,490.42 GB
- Broad contents: photography, general files, side work, code repositories,
  MEGA files, and recovery utilities
- Largest areas: `stuff` (196.86 GB), `Photography` (121.86 GB),
  `Program Files (x86)` (55.13 GB), `side-work` (6.48 GB)
- Must copy before reuse: `Photography`, `stuff`, `side-work`, `github`,
  `optoro`, and other personal/work files

### ST8000DX001-3GK101 — 8 TB

- Current drive letter: `G:`
- Approximate free space: 5,115.15 GB
- Broad contents: game libraries, Portal SDK files, a Samsung 870 image,
  downloads, and game/mod data
- Largest areas: `SteamLibrary` (1,191.20 GB), `Blizzard` (422.24 GB),
  `Samsung-evo-870-img` (304.94 GB), `Program Files` (133.61 GB),
  `XboxGames` (100.05 GB), and `EA-Origin` (90.27 GB)
- Must copy before reuse: `PortalSDK`, the `Samsung-evo-870-img` image,
  and any games or mods that will not be re-downloaded

## Captured volume information

| Letter | Label | File system | Size | Free |
|---|---|---|---:|---:|
| C: | *(none)* | NTFS | 929.94 GB | 418.16 GB |
| D: | System Reserved | NTFS | 0.49 GB | 0.47 GB |
| E: | *(none)* | NTFS | 476.94 GB | 369.47 GB |
| F: | *(none)* | NTFS | 2,794.39 GB | 2,490.42 GB |
| G: | Games | NTFS | 7,452.02 GB | 5,115.15 GB |
| S: | Stream | NTFS | 476.94 GB | 444.73 GB |
| H:, I: | *(no media)* | — | — | — |

The folder sizes above are approximate recursive totals. Protected folders
may not have been fully inspected. The `Users` folders and named work/media
folders are the priority for backup; Windows, Program Files, recycle bins,
and system metadata generally do not need to be copied.

## Drive age estimates

These are **model age estimates**, not the age of the individual physical
drives. Windows did not expose SMART power-on hours, and no purchase records
were available, so actual manufacture, purchase, and usage dates cannot be
determined from this machine alone.

As of **2026-12-05**:

| Drive/model | Earliest reliable model date | Approximate model age |
|---|---:|---:|
| Samsung 870 EVO 1TB | 2021-01-20 | 5 years, 10 months |
| Samsung 850 PRO 512GB | 2014-07-01 | 12 years, 5 months |
| Samsung 840 PRO Series | 2012-09-24 | 14 years, 2 months |
| Seagate ST33000651AS | 2011-03 | 15 years, 9 months |
| Seagate ST8000DX001 | 2015 documentation; exact retail date uncertain | About 11 years |

Sources:

- [Samsung 870 EVO release](https://news.samsungsemiconductor.com/global/samsung-introduces-latest-in-its-worlds-best-selling-consumer-sata-ssd-series-the-870-evo/)
- [Samsung 850 PRO announcement](https://news.samsung.com/global/samsung-introduces-new-branded-ssd-powered-by-3d-v-nand)
- [Samsung 840 PRO launch coverage](https://pcper.com/2012/09/samsung-launches-new-840-840-pro-ssd-series-at-global-ssd-summit/)
- [Seagate ST33000651AS shipping announcement](https://techcrunch.com/2011/03/01/seagate-now-shipping-a-3tb-enterprise-hard-drive/)
- [Seagate 8TB product documentation](https://www.seagate.com/www-content/product-content/desktop-hdd-fam/en-us/docs/100782401c.pdf)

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

foreach ($path in 'C:\', 'E:\', 'F:\', 'G:\', 'S:\') {
    Show-DriveContentSummary $path
}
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
