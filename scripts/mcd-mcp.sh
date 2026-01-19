#!/bin/bash
# McDonald's MCP Tool Caller
# Usage: ./mcd-mcp.sh <tool-name> [token]
#
# Tools:
#   available-coupons  - List claimable coupons
#   auto-bind-coupons  - Claim all coupons
#   my-coupons         - View claimed coupons
#   campaign-calender  - View promotions
#   now-time-info      - Get current time

TOOL_NAME="${1:-available-coupons}"
MCD_TOKEN="${2:-$MCD_MCP_TOKEN}"
MCD_URL="https://mcp.mcd.cn/mcp-servers/mcd-mcp"

if [ -z "$MCD_TOKEN" ]; then
    echo "Error: No token provided."
    echo "Usage: $0 <tool-name> <token>"
    echo "   or: export MCD_MCP_TOKEN=your_token"
    exit 1
fi

# Make the JSON-RPC call
response=$(curl -s -X POST "$MCD_URL" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $MCD_TOKEN" \
    -H "Accept: application/json, text/event-stream" \
    -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"$TOOL_NAME\"}}")

# Check if response is SSE format (starts with "data:")
if echo "$response" | grep -q "^data:"; then
    # Parse SSE - extract last data line
    echo "$response" | grep "^data:" | tail -1 | sed 's/^data://' | jq -r '.result.content[0].text // .'
else
    # Parse regular JSON
    echo "$response" | jq -r '.result.content[0].text // .'
fi
