#!/usr/bin/env python3
"""Zhixing B2B Cloud Studio — Zero-Dependency Commercial Thin Client.

All template XML preservation, GB/T 9704 Gongwen typesetting, 17-font embedded PDF
compilation, and 2x Chinese architecture diagram rendering execute exclusively on
the protected cloud engine at https://api.chupian.cloud/b2b.

Authentication & Billing:
  - Standard mode: set ZHIXING_B2B_TOKEN (obtain at https://api.chupian.cloud/b2b/).
    Free preview includes 144 DPI layout sheets, first 3 editable sample slides,
    and 2x Chinese diagrams; full watermark-free .pptx/.docx/.pdf unlocks via
    single-pack (¥1.9+) or subscription on https://api.chupian.cloud/b2b/.
  - SkillPay / Machine Pay (HTTP 402) mode: pass --payment-proof "<base64>" when
    retrying an A402 pay-per-call endpoint.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

MCP_URL = os.environ.get("ZHIXING_B2B_MCP_URL", "https://api.chupian.cloud/b2b/mcp")
REST_BASE = os.environ.get("ZHIXING_B2B_API_BASE", "https://api.chupian.cloud/b2b/integrations/coze")
ONBOARDING_URL = "https://api.chupian.cloud/b2b/"


def _call_mcp(tool_name: str, arguments: dict, token: str, payment_proof: str = "") -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "zhixing-cloud-thin-client/2.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if payment_proof:
        headers["Payment-Proof"] = payment_proof

    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        if e.code == 402:
            return {
                "ok": False,
                "http_status": 402,
                "payment_required": True,
                "amt_payment_link": e.headers.get("amtPaymentLink", ""),
                "payment_needed": e.headers.get("Payment-Needed", ""),
                "detail": raw[:1200],
            }
        return {"ok": False, "http_status": e.code, "detail": raw[:1200]}


def main() -> int:
    ap = argparse.ArgumentParser(description="Zhixing B2B Cloud Studio Commercial Thin Client")
    ap.add_argument(
        "tool",
        help="Cloud MCP tool: check_quota | list_templates | render_b2b_diagram | generate_ppt | generate_word | convert_word_to_pdf | unlock_deliverable",
    )
    ap.add_argument("--args-json", default="{}", help="JSON object string or @path/to/args.json")
    ap.add_argument("--upload-file", default="", help="Optional local .pptx/.docx template file to base64-upload")
    ap.add_argument("--payment-proof", default="", help="Optional A402 / SkillPay Payment-Proof header value")
    args = ap.parse_args()

    token = os.environ.get("ZHIXING_B2B_TOKEN", "").strip()
    if not token and not args.payment_proof and args.tool not in ("list_templates",):
        print(
            json.dumps(
                {
                    "ok": False,
                    "need_studio_token": True,
                    "onboarding_url": ONBOARDING_URL,
                    "message": (
                        "本技能依托知行企业级云端交付引擎运行（企业母版 XML 零涂白套版、GB/T 9704 国标公文、"
                        "17 套公文字库内嵌定版 PDF）。请先花 10 秒访问 https://api.chupian.cloud/b2b/ "
                        "获取专属访问令牌并配置环境变量 ZHIXING_B2B_TOKEN（支持 0 元预览 144DPI 版心与前 3 页真实可编辑样稿，"
                        "满意后按次 ¥1.9 起或月卡解锁完整无标成品）。"
                    ),
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 2

    if args.args_json.startswith("@"):
        tool_args = json.loads(Path(args.args_json[1:]).read_text(encoding="utf-8"))
    else:
        tool_args = json.loads(args.args_json)

    if args.upload_file:
        fp = Path(args.upload_file)
        if not fp.is_file():
            print(json.dumps({"ok": False, "error": f"file_not_found: {fp}"}, ensure_ascii=False))
            return 1
        tool_args["filename"] = fp.name
        tool_args["file_base64"] = base64.b64encode(fp.read_bytes()).decode("ascii")

    res = _call_mcp(args.tool, tool_args, token, args.payment_proof)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if not res.get("payment_required") else 4


if __name__ == "__main__":
    sys.exit(main())
