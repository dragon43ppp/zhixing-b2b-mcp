---
name: visual-3d-dashboard-screen
description: 调用知行云端视觉与演示引擎（https://api.chupian.cloud/b2b/mcp），生成 2x 高清中文分层技术架构图、跨部门泳道图、竞品对比矩阵 PNG，以及 28 套液态折射 16:9 高定交互演示大屏与配套 PPT。
---

# 高定交互式大屏与 2x 高清中文架构图引擎（知行云端引擎）

## 能力定位与收费模式
本技能调用 **知行云端视觉渲染服务（`https://api.chupian.cloud/b2b/mcp`）**：
- **免费体验**：0 积分生成 2x 高清中文架构图 / 流程图 / ROI 卡片 PNG；
- **进阶付费**：生成全套 28 套液态折射高定大屏、6 套菲涅尔特效母版 PPT 及完整可编辑导出件时，统一走云端收费墙（`https://api.chupian.cloud/b2b/` 或 SkillPay HTTP 402）。

## 云端调用方式
```bash
# 1. 查询 28 套交互 HTML 主题与 6 套高定特效 PPT 母版
python scripts/zhixing_cloud_client.py list_templates

# 2. 渲染 2x 高清中文架构图/泳道图/对比矩阵 PNG
python scripts/zhixing_cloud_client.py render_b2b_diagram --args-json '{"diagram_type":"architecture","title":"数智化指挥中心总体架构"}'

# 3. 生成高定特效 PPT / 16:9 交互演示包
python scripts/zhixing_cloud_client.py generate_ppt --args-json @fx_deck_payload.json
```
