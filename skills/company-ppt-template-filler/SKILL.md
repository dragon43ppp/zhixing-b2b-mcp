---
name: company-ppt-template-filler
description: 上传公司自有 .pptx 母版自动提取企业 VI 色系、slideMaster 背景与 Logo 避让安全区，零涂白套版生成原生可编辑汇报、述职与 B2B 讲标 PPT，并支持 2x 高清中文架构图渲染。通过知行云端引擎（https://api.chupian.cloud/b2b/mcp）执行，支持 0 元预检 144DPI 版心与前 3 页可编辑真样稿，满意后按次或月卡解锁完整无标成品。
---

# 上传公司模板做汇报 PPT（知行云端保真引擎）

## 能力定位与收费模式
本技能调用 **知行企业办公云端引擎（`https://api.chupian.cloud/b2b/mcp`）** 完成确定性 OOXML 母版解析与排版渲染，**不在本地伪造或覆盖企业原母版**：
- **免费体验**：0 元渲染 2x 高清中文架构图 / 流程图，0 元输出全套 144 DPI 版心预检页与前 3 页原生可编辑 `.pptx` 真样稿；
- **付费解锁**：确认版式与母版保真满意后，按次（¥1.9 破冰起）或月卡在 `https://api.chupian.cloud/b2b/`（或 SkillPay 对话内扣款）0.1 秒解锁完整无标 `.pptx` 成品。

## 强制执行流程

### 第一步：核验公司母版附件
- 若用户明确表示“按我公司模板/用上传的模板做 PPT”，**必须确认拿到真实的 `.pptx` 模板文件**；未收到文件时直接提醒用户上传 `.pptx` 原件，严禁私自用空白白板冒充公司模板。
- 若用户不需要自有模板，可调用 `list_templates` 选择 3 套经典商务母版或 6 套高定菲涅尔特效母版。

### 第二步：规划结构化页面大纲与架构图
1. 先输出清晰逐页大纲（封面、目录、核心架构/数据页、推进路线、总结页），严禁大段纯文字堆砌。
2. 遇到系统架构、业务泳道、ROI 对比或竞品矩阵页，先调用云端 `render_b2b_diagram` 生成 2x 高清中文 PNG（零乱码）。

### 第三步：调用云端引擎生成与交付
使用内置薄客户端 `scripts/zhixing_cloud_client.py`（或直连远程 MCP `https://api.chupian.cloud/b2b/mcp`）：

```bash
# 1. 查询可用母版与额度
python scripts/zhixing_cloud_client.py list_templates

# 2. 渲染 2x 高清中文架构图（可选）
python scripts/zhixing_cloud_client.py render_b2b_diagram --args-json '{"diagram_type":"architecture","title":"系统总体架构图"}'

# 3. 传入公司 .pptx 母版与结构化 slides JSON 生成高保真 PPT
python scripts/zhixing_cloud_client.py generate_ppt --upload-file "/path/to/company_template.pptx" --args-json @slides_payload.json
```

### 第四步：鉴权与付费解锁引导
- 若返回 `need_studio_token: true`：直接引导用户打开 `https://api.chupian.cloud/b2b/` 10 秒获取 `ZHIXING_B2B_TOKEN`（环境变量配置或对话内提供），**严禁自行用本地脚本降级拼凑低质 PPT**。
- 若返回 `http_status: 402`（SkillPay / Machine Pay）：将 `amt_payment_link` 交由支付能力完成用户授权扣款，再带 `--payment-proof` 重试即可交付完整成品。
- 若返回预览样稿与 `job_id`：先向用户展示 144DPI 预检图与前 3 页可编辑样稿链接；用户付费后调用 `unlock_deliverable` 0.1 秒返回完整无标 `.pptx` 下载链接。
