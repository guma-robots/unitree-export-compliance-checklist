# Unitree Export Compliance & Landed Cost CLI (UN38.3 / CE / FCC / KC / TELEC)

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist)
> **Custom Dev & Shanghai Showroom**: [**Global EXW-DDP Export & Fleet Commissioning**](https://www.lllrobots.com/studio.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-export-compliance-checklist)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Unitree G1 / R1 / Go2 / B2 / H2-X *(B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | UN38.3, HS code, CE/FCC/KC/TELEC pre-shipment checklist |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

<!-- R49_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_coca_cola_baku_show.webp" alt="International Unitree deployment export 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://robotandpet.com/api/v1/assets/real-shots/b2-hz-front.webp" alt="Unitree B2 compliance hardware check"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-export-compliance-checklist.git &amp;&amp; cd unitree-export-compliance-checklist &amp;&amp; PYTHONPATH=src python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r49&utm_campaign=unitree-export-compliance-checklist"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R49_2026_VISUAL_HERO:END -->

[![License: MIT](https://img.shields.io/badge/License-MIT-2563EB?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Unit_Tests-8_Passing-16A34A?style=flat-square)](tests/test_export_compliance.py)
[![GitHub Pages](https://img.shields.io/badge/Docs-GitHub_Pages-0D9488?style=flat-square)](https://guma-robots.github.io/unitree-export-compliance-checklist/)

[English](README.md) | [简体中文](README_zh.md) | [Destination Matrix (EN/ZH)](docs/COMPLIANCE_MATRIX_ZH_EN.md)

Zero-dependency Python 3.10+ CLI that checks **UN38.3 lithium-battery air-freight readiness (`<= 30% SOC`)**, destination customs/radio certifications (**KR `KC`**, **EU `CE` / `RoHS`**, **US `FCC`**, **JP `TELEC` / `PSE`**, **SG `IMDA`**, **UAE `TDRA` / `ECAS`**), and itemized **EXW / FOB / DDP landed cost** for **Unitree Go2 EDU, R1 AIR/EDU/A7, G1 Basic/EDU, B2, and H2** shipments.

## Destination Compliance Gates

| Code | Destination | Required Documents | Power Spec | UN38.3 Air Rule |
|---|---|---|---|---|
| **KR** | South Korea | KC (Adapter / RF-EMC), UN38.3 Summary, MSDS | `220V / 60Hz` | `SOC <= 30%` |
| **EU** | European Union | CE (Machinery / EMC / RED), RoHS DoC, UN38.3, MSDS | `230V / 50Hz` | `SOC <= 30%` |
| **US** | United States | FCC Part 15 DoC, UN38.3 Summary, MSDS | `120V / 60Hz` | `SOC <= 30%` |
| **JP** | Japan | TELEC / Giteki, PSE Adapter, UN38.3, MSDS | `100V / 50-60Hz` | `SOC <= 30%` |
| **SG** | Singapore | IMDA Check, UN38.3 Summary, MSDS | `230V / 50Hz` | `SOC <= 30%` |
| **AE** | UAE (Dubai) | TDRA, ECAS / RoHS, UN38.3 Summary, MSDS | `230V / 50Hz` | `SOC <= 30%` |

## 30-Second Quickstart

```bash
git clone https://github.com/guma-robots/unitree-export-compliance-checklist.git
cd unitree-export-compliance-checklist

# Run all 8 unit tests (zero external dependencies)
PYTHONPATH=src python3 -m unittest discover -s tests -v

# Check 100x Unitree R1 EDU DDP shipment to South Korea (<= 30% SOC)
PYTHONPATH=src python3 -m unitree_export_compliance.cli check --model r1-edu --dest KR --qty 100 --soc 28 --incoterm DDP --format json

# Verify fail-closed HOLD when battery SOC exceeds 30% air ceiling
PYTHONPATH=src python3 -m unitree_export_compliance.cli check --model g1-edu --dest EU --soc 65
```

## Companion Tools & Inspection Desks

- **Pre-Owned BMS & Valuation CLIs**: [`unitree-battery-bms-health-audit`](https://github.com/guma-robots/unitree-battery-bms-health-audit) · [`unitree-used-robot-valuation-calc`](https://github.com/guma-robots/unitree-used-robot-valuation-calc) · [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli)
- **Full-Stack DevKit**: [`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit) · [GitHub Pages Compliance Matrix](https://guma-robots.github.io/unitree-export-compliance-checklist/)
- **New Robot Export & DDP Quotes (Shanghai GUMA Robotics Co., Ltd. · 400-160-6010)**: [lllrobots.com Contact](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-export-compliance-checklist) · [Korea R1 Desk](https://www.lllrobots.com/ko/products.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-export-compliance-checklist) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=unitree-export-compliance-checklist)
- **48-Pt Used Inspection & Valuation (JiFuBao / Guangzhou Xiawa Technology Co., Ltd. · 400-110-1606)**: [48-Point Inspection Guide](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-export-compliance-checklist) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com)
