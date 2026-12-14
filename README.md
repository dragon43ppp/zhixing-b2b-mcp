# Zhixing B2B Office Studio — Remote MCP Server & Cloud Skills

**知行企业模板 PPT 与 GB/T 9704 国标红头公文云端引擎**（沈阳市铁西区知行计算机软件开发工作室）

提供面向政企 B2B 售前、汇报述职与党政公文场景的确定性云端交付服务：
- **企业自有 `.pptx` 母版 XML 级零涂白套版**：自动提取 `theme1.xml` VI 色系与 Logo 安全区，输出原生可编辑 `.pptx` 与 144 DPI 版心预检页；
- **GB/T 9704 国标红头公文 & 单位 `.docx` 模板继承**：严格执行小标宋 / 仿宋 / 黑体 / 楷体国标层级，云端 17 套公文字库全量内嵌直出防乱码定版 PDF；
- **2x 高清中文架构图 / 泳道图 / 对比矩阵 PNG**：确定性渲染，彻底消除 AI 绘图汉字乱码；
- **B2B 政企技术标书控标排版**：拆解招标评分点与星号废标项，一键组装商务蓝标书 Word 与定版 PDF。

## 远程 MCP 接入（Streamable HTTP）

- **Endpoint**: `https://api.chupian.cloud/b2b/mcp`
- **Transport**: `streamableHttp` (`protocolVersion: 2025-03-26`)
- **Auth**: `Authorization: Bearer <ZHIXING_B2B_TOKEN>`
- **获取令牌 / 计费说明**: 访问 [https://api.chupian.cloud/b2b/](https://api.chupian.cloud/b2b/) 10 秒登录领取访问令牌。
  - **免费体验**：0 元渲染 2x 高清中文架构图、全套 144 DPI 版心预检页与前 3 页可编辑真样稿；
  - **付费解锁**：完整无标 `.pptx / .docx / .pdf` 成品按次（¥1.9 起）或会员解锁。

```json
{
  "mcpServers": {
    "zhixing-b2b-studio": {
      "type": "streamableHttp",
      "url": "https://api.chupian.cloud/b2b/mcp",
      "headers": {
        "Authorization": "Bearer ${ZHIXING_B2B_TOKEN}"
      }
    }
  }
}
```

## 包含的云端薄壳 Skills（零本地渲染依赖）

| Skill | 适用场景 | 路径 |
| :--- | :--- | :--- |
| `company-ppt-template-filler` | 上传公司 `.pptx` 母版做汇报/述职/讲标 PPT | `skills/company-ppt-template-filler/SKILL.md` |
| `gongwen-word-typeset-pdf` | GB/T 9704 国标红头公文与 17 套公文字库内嵌定版 PDF | `skills/gongwen-word-typeset-pdf/SKILL.md` |
| `presales-tender-bid-word` | B2B 政企技术标书与招标评分点/废标项核验 | `skills/presales-tender-bid-word/SKILL.md` |
| `visual-3d-dashboard-screen` | 2x 高清中文架构图、泳道图与 16:9 交互汇报大屏 | `skills/visual-3d-dashboard-screen/SKILL.md` |

## 联系与支持
- 官网与令牌控制台：https://api.chupian.cloud/b2b/
- 客服邮箱：396722082@qq.com
