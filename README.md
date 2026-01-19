# McDonald's Coupon Skill for Claude Code

A Claude Code skill that connects to McDonald's China MCP Server, helping users discover promotions, claim coupons, and manage their coupon wallet.

## Features

- 🎫 **Query Coupons** - See all available 麦麦省 coupons
- ✨ **One-Click Claim** - Claim all coupons automatically
- 💼 **View Wallet** - Check your claimed coupons
- 📅 **Campaign Calendar** - Discover ongoing and upcoming promotions

## Installation

### For Claude Code Users

Copy `SKILL.md` to your Claude Code skills directory:

```bash
# Clone this repo
git clone https://github.com/ennann/mcd-skill.git

# Copy to Claude Code skills
cp -r mcd-skill ~/.claude/skills/mcdonalds-coupons
```

### Standalone Usage

You can also use the scripts directly without Claude Code:

```bash
# Set your token
export MCD_MCP_TOKEN=your_token_here

# Use Python script
python scripts/mcd-mcp.py available-coupons

# Or bash script
./scripts/mcd-mcp.sh available-coupons
```

## Getting Your MCP Token

1. Visit https://open.mcd.cn/mcp
2. Click **登录** (Login) in the top right
3. Login with your phone number
4. Click **控制台** (Console) → **激活** (Activate)
5. Copy your token

## Available Commands

| Command | Description |
|---------|-------------|
| `available-coupons` | List coupons you can claim |
| `auto-bind-coupons` | Claim all available coupons |
| `my-coupons` | View your claimed coupons |
| `campaign-calender` | See promotions calendar |
| `now-time-info` | Get current server time |

## Example Usage

### With Claude Code

Just ask naturally:

```
You: 有什么麦当劳优惠？
Claude: [Uses skill to query and display coupons]

You: 帮我一键领券
Claude: [Claims all available coupons]
```

### Direct Script Usage

```bash
# Query available coupons
python scripts/mcd-mcp.py available-coupons $MCD_MCP_TOKEN

# Claim all coupons
python scripts/mcd-mcp.py auto-bind-coupons $MCD_MCP_TOKEN

# View your wallet
python scripts/mcd-mcp.py my-coupons $MCD_MCP_TOKEN
```

## MCP Protocol Details

This skill uses McDonald's official MCP (Model Context Protocol) server:

- **URL**: `https://mcp.mcd.cn/mcp-servers/mcd-mcp`
- **Protocol**: Streamable HTTP with JSON-RPC 2.0
- **Auth**: Bearer token in Authorization header
- **Rate Limit**: 600 requests/minute

## File Structure

```
mcd-skill/
├── SKILL.md              # Main skill definition for Claude Code
├── README.md             # This file
└── scripts/
    ├── mcd-mcp.py        # Python client (works with stdlib)
    └── mcd-mcp.sh        # Bash client (requires curl + jq)
```

## Contributing

Feel free to open issues or PRs! Some ideas:

- Add support for specific coupon filtering
- Create a web UI
- Add notification for new coupons

## License

MIT

## Disclaimer

This is an unofficial tool. McDonald's and 麦当劳 are trademarks of McDonald's Corporation.
