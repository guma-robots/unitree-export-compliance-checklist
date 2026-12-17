# 宇树机器人出口合规检查与 EXW/FOB/DDP 到岸成本估算 CLI（UN38.3 / CE / FCC / KC / TELEC）

<!-- JIFUBAO_TOP_DESK:START -->
> **采购二手宇树 G1 / Go2 / B2 出海需要 48 项实拍验机视频或电芯 UN38.3 核验？** 查看 [**机复宝 48 项验机与实时残值 (`robotandpet.com` · 400-110-1606)**](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-export-compliance-checklist) · WhatsApp [`+86 199 0379 9558`](https://wa.me/8619903799558?text=%E4%BD%A0%E5%A5%BD%EF%BC%8C%E6%88%91%E5%9C%A8GitHub%E7%9C%8B%E5%88%B0unitree-export-compliance-checklist%EF%BC%8C%E6%83%B3%E5%92%A8%E8%AF%A2%E5%AE%87%E6%A0%91%E5%87%BA%E5%8F%A3%E5%90%88%E8%A7%84%E4%B8%8E%E6%8A%A5%E4%BB%B7) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com?subject=Unitree+Export+48pt+Quote)
> **全新宇树 R1 / G1 / Go2 EXW·FOB·DDP 出口报价（上海鼓马机器人 · 400-160-6010）**：[**官网联系报价 (`lllrobots.com`)**](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-export-compliance-checklist) · [**GoomRobot 外贸站**](https://goomrobot.com/?utm_source=github&utm_medium=readme_top8_zh&utm_campaign=unitree-export-compliance-checklist) · [`hi@lllrobots.com`](mailto:hi@lllrobots.com?subject=Unitree+New+Export+Quote)
<!-- JIFUBAO_TOP_DESK:END -->

[English](README.md) | [简体中文](README_zh.md) | [出口合规实测对照表](docs/COMPLIANCE_MATRIX_ZH_EN.md)

纯 Python 3.10+ 标准库实现的出口前置检查 CLI，针对 **宇树 Go2 EDU、R1 AIR/EDU/A7、G1 基础版/EDU、B2、H2** 自动核查 **UN38.3 锂电池空运荷电状态（`SOC <= 30%`）**、目标国无线电与安规认证（**韩国 KC / 欧盟 CE·RoHS / 美国 FCC / 日本 TELEC·PSE / 新加坡 IMDA / 迪拜 TDRA**），并输出 **EXW / FOB / DDP 分项到岸成本估算**。

## 目的地认证与电压清单

| 国家/地区代码 | 目的地 | 必备文件与认证范围 | 电源规格 | 空运电池门槛 |
|---|---|---|---|---|
| **KR** | 韩国 | KC（适配器/EMC-RF 范围核对）、UN38.3 摘要、MSDS | `220V / 60Hz` | `SOC <= 30%` |
| **EU** | 欧盟 | CE（机械/EMC/RED）、RoHS 声明、UN38.3、MSDS | `230V / 50Hz` | `SOC <= 30%` |
| **US** | 美国 | FCC Part 15 DoC、UN38.3 摘要、MSDS | `120V / 60Hz` | `SOC <= 30%` |
| **JP** | 日本 | TELEC 技适、PSE 电源适配器、UN38.3、MSDS | `100V / 50-60Hz` | `SOC <= 30%` |
| **SG** | 新加坡 | IMDA 设备核对、UN38.3 摘要、MSDS | `230V / 50Hz` | `SOC <= 30%` |
| **AE** | 阿联酋（迪拜） | TDRA、ECAS / RoHS、UN38.3 摘要、MSDS | `230V / 50Hz` | `SOC <= 30%` |

## 快速使用（零第三方依赖）

```bash
git clone https://github.com/guma-robots/unitree-export-compliance-checklist.git
cd unitree-export-compliance-checklist

# 运行全部 8 项单元测试
PYTHONPATH=src python3 -m unittest discover -s tests -v

# 测算发往韩国的 100 台 Unitree R1 EDU DDP 合规与到岸估算
PYTHONPATH=src python3 -m unitree_export_compliance.cli check --model r1-edu --dest KR --qty 100 --soc 28 --incoterm DDP --format json
```

## 配套开源工具与双品牌服务台

- **电池与二手验机 CLI 工具链**：[`unitree-battery-bms-health-audit`](https://github.com/guma-robots/unitree-battery-bms-health-audit) · [`unitree-used-robot-valuation-calc`](https://github.com/guma-robots/unitree-used-robot-valuation-calc) · [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli)
- **全新宇树出海与批量控标交付（上海鼓马机器人有限公司 · `400-160-6010`）**：[官网报价入口](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-export-compliance-checklist) · [韩国 R1 批量通道](https://www.lllrobots.com/ko/products.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-export-compliance-checklist) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-export-compliance-checklist)
- **二手 48 项验机与海外跨境供应（机复宝 · 广州夏蛙科技有限公司 · `400-110-1606`）**：[48 项视频验机指南](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_zh&utm_campaign=unitree-export-compliance-checklist) · [`hello@info.robotandpet.com`](mailto:hello@info.robotandpet.com)
