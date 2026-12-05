# Whisper Beast 2026 — Windows Build Migration Handoff

**Date:** 2026-12-05  
**Purpose:** Continue the Windows installation and old-PC-to-new-build migration from a separate PowerShell/Copilot session.

## Migration state

- The existing PC is running Windows 10 Pro.
- `slmgr /dli` confirmed:
  - Professional edition
  - `RETAIL` channel
  - Licensed
- Windows Activation reports that the license is linked to Eric's Microsoft account.
- The original Windows 10 retail USB/key media was not available.
- A Windows 11 installation USB was successfully created with Microsoft's Media Creation Tool on 2026-12-05.
- The USB creation initially appeared stuck at 56% and 99%, then completed successfully. Do not remove it until the completion message appears.
- The new build will use **Windows 11 Pro** and the existing retail license.

## Windows installation plan

1. Finish assembling the new PC.
2. Connect the Windows 11 USB.
3. Boot the new PC from the USB.
4. Select **Windows 11 Pro**.
5. Choose **Custom install**.
6. Select the Samsung 9100 Pro's unallocated space.
7. Choose **I don't have a product key**.
8. Complete setup and sign in with the same Microsoft account.
9. If activation is not automatic:
   - Settings → System → Activation
   - Troubleshoot
   - **I changed hardware recently**
   - Select the old PC/license

Do not wipe the old PC until the new installation is activated and the required files are backed up. Do not use the same license on both PCs at the same time.

## New build hardware context

- CPU: AMD Ryzen 7 9850X3D
- Motherboard: ASRock X870 LiveMixer WiFi
- Memory: KLEVV FIT V 32GB (2x16GB) DDR5-6000 CL30, model `5AGU880-60A300L`, AMD EXPO
- Storage: Samsung 9100 Pro 2TB PCIe 5.0 NVMe
- GPU: Existing Nvidia RTX 3080 12GB
- Case: Fractal Design Define 7
- Cooler: Arctic Liquid Freezer III Pro 360 A-RGB
- PSU: Corsair RM1000e 1000W
- Case fans: use the three included Define 7 fans initially; the 360mm radiator uses its three 120mm fans

## System information to capture before migration

From the old Windows PC, save a sanitized report in this repository at:

```text
reference/pre-upgrade-system.txt
```

Capture CPU, motherboard, RAM capacity/speed, GPU model/VRAM, storage models/capacities, Windows version, BIOS version, and monitor information. Do **not** record product keys, serial numbers, MAC addresses, IP addresses, or account details.

After the new PC is working, create:

```text
reference/post-upgrade-system.txt
```

Use the same fields so the two reports can be compared.

## Benchmark baseline

Existing-system UserBenchmark report:

https://www.userbenchmark.com/UserRun/68032408

Recorded baseline:

- Game: 71%
- Desk: 86%
- Work: 64%
- CPU: Intel Core i7-6850K — 82.6%
- GPU: Nvidia RTX 3080 12GB — 79.6%
- RAM: Corsair Vengeance LPX DDR4-2666 C16 4x8GB — 105.1%
- Motherboard: Gigabyte GA-X99-Ultra Gaming-CF
- Storage includes Samsung 870 EVO 1TB, Samsung 850 Pro 512GB, Samsung 840 Pro 512GB, and HDD/USB storage

Treat these as a historical baseline. Benchmark revisions and system conditions can change the percentages.

## Repository workflow from PowerShell

The repository is:

```text
C:\Users\emckenna\OneDrive\Documents\GitHub\my-new-build
```

Start Copilot from that directory:

```powershell
cd "C:\Users\emckenna\OneDrive\Documents\GitHub\my-new-build"
copilot
```

Use `/login` if prompted. Before committing any generated hardware report, inspect it for secrets:

```powershell
git diff -- reference
```

This project remains plain HTML, CSS, vanilla JavaScript, and Python. Do not add Node, npm, a bundler, a backend, or a build system.

## Recommended awesome-copilot plugins

These are the closest matches found in the `awesome-copilot` marketplace:

| Plugin | Use |
|---|---|
| `microsoft-docs` | Ground Windows, PowerShell, hardware, driver, and configuration questions in official Microsoft documentation. |
| `windbg` | Diagnose Windows hangs, crashes, bugchecks, driver problems, and kernel issues if the old or new system becomes unstable. |
| `windows-app-storage-inspector-cleanup` | Inspect disk usage and safely identify cleanup candidates after migration. |

Install from Copilot CLI if needed:

```text
copilot plugin install microsoft-docs@awesome-copilot
copilot plugin install windbg@awesome-copilot
copilot plugin install windows-app-storage-inspector-cleanup@awesome-copilot
```

`winappcli` and `winui` were also listed, but they target Windows application development and are not useful for this hardware migration.

## Immediate next session prompt

```text
Continue the Whisper Beast 2026 Windows migration. Read migration/windows-build-migration-handoff.md first. Help me capture a sanitized pre-upgrade system report, verify the Windows 11 USB and retail-license activation plan, and do not expose or store any product keys, serial numbers, MAC addresses, IP addresses, or account information.
```
