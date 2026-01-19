#!/usr/bin/env python3
"""
McDonald's MCP Client - Standalone Python script
No dependencies beyond standard library + requests/httpx

Usage:
    python mcd-mcp.py available-coupons
    python mcd-mcp.py auto-bind-coupons
    python mcd-mcp.py my-coupons
    python mcd-mcp.py campaign-calender
    python mcd-mcp.py now-time-info

Token sources (in order of priority):
    1. Command line argument: python mcd-mcp.py <tool> <token>
    2. Environment variable: MCD_MCP_TOKEN
    3. Token manager: ~/.mcd-tokens.json (managed by token-manager.py)
"""

import json
import os
import sys
from pathlib import Path

MCD_URL = "https://mcp.mcd.cn/mcp-servers/mcd-mcp"
TOKEN_FILE = Path.home() / ".mcd-tokens.json"

TOOLS = {
    "available-coupons": "查询可领取的优惠券",
    "auto-bind-coupons": "一键领取所有优惠券",
    "my-coupons": "查看我的优惠券",
    "campaign-calender": "查看活动日历",
    "now-time-info": "获取当前时间",
}


def get_token_from_manager() -> tuple:
    """从 token manager 获取当前 token，返回 (name, token)"""
    if not TOKEN_FILE.exists():
        return None, None
    try:
        with open(TOKEN_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        current = data.get("current")
        if current and current in data.get("tokens", {}):
            return current, data["tokens"][current]
    except:
        pass
    return None, None


def call_mcp(tool_name: str, token: str) -> str:
    """Call McDonald's MCP and return the text result."""

    # Try httpx first, fall back to requests, then urllib
    try:
        import httpx
        client_module = "httpx"
    except ImportError:
        try:
            import requests
            client_module = "requests"
        except ImportError:
            client_module = "urllib"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
        "Accept": "application/json, text/event-stream",
    }

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name}
    }

    if client_module == "httpx":
        import httpx
        response = httpx.post(MCD_URL, headers=headers, json=payload, timeout=30)
        text = response.text
    elif client_module == "requests":
        import requests
        response = requests.post(MCD_URL, headers=headers, json=payload, timeout=30)
        text = response.text
    else:
        import urllib.request
        req = urllib.request.Request(
            MCD_URL,
            data=json.dumps(payload).encode('utf-8'),
            headers=headers,
            method='POST'
        )
        with urllib.request.urlopen(req, timeout=30) as response:
            text = response.read().decode('utf-8')

    # Parse response - handle both JSON and SSE formats
    if text.startswith("data:"):
        # SSE format - find last data line
        for line in reversed(text.split("\n")):
            if line.startswith("data:"):
                data = line[5:].strip()
                if data:
                    result = json.loads(data)
                    break
    else:
        result = json.loads(text)

    # Extract text content
    if "result" in result and "content" in result["result"]:
        content = result["result"]["content"]
        for item in content:
            if item.get("type") == "text":
                return item.get("text", "")

    return json.dumps(result, ensure_ascii=False, indent=2)


def main():
    # Get tool name
    if len(sys.argv) < 2:
        print("McDonald's MCP Client")
        print("=" * 40)
        print("\nUsage: python mcd-mcp.py <tool-name> [token]")
        print("\nAvailable tools:")
        for name, desc in TOOLS.items():
            print(f"  {name:20} - {desc}")
        print("\nSet token: export MCD_MCP_TOKEN=your_token")
        print("Get token: https://open.mcd.cn/mcp")
        sys.exit(0)

    tool_name = sys.argv[1]

    if tool_name not in TOOLS:
        print(f"Error: Unknown tool '{tool_name}'")
        print(f"Available: {', '.join(TOOLS.keys())}")
        sys.exit(1)

    # Get token (priority: arg > env > token manager)
    token = None
    token_source = None

    if len(sys.argv) > 2:
        token = sys.argv[2]
        token_source = "command line"
    elif os.environ.get("MCD_MCP_TOKEN"):
        token = os.environ.get("MCD_MCP_TOKEN")
        token_source = "environment variable"
    else:
        name, managed_token = get_token_from_manager()
        if managed_token:
            token = managed_token
            token_source = f"token manager ({name})"

    if not token:
        print("Error: No MCP token configured.")
        print("\n" + "=" * 50)
        print("📝 首次使用？请先添加 Token:")
        print("=" * 50)
        print("\n1. 获取 Token:")
        print("   访问 https://open.mcd.cn/mcp")
        print("   登录 → 控制台 → 激活")
        print("\n2. 添加 Token (选择一种方式):")
        print("\n   方式 A - 使用 Token Manager (推荐，支持多账号):")
        print("   python token-manager.py add personal <your_token>")
        print("\n   方式 B - 环境变量:")
        print("   export MCD_MCP_TOKEN=<your_token>")
        print("\n   方式 C - 命令行参数:")
        print("   python mcd-mcp.py available-coupons <your_token>")
        print("\n" + "=" * 50)
        sys.exit(1)

    # Show which token is being used
    print(f"[Using token from {token_source}]", file=sys.stderr)

    # Call MCP
    try:
        result = call_mcp(tool_name, token)
        print(result)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
