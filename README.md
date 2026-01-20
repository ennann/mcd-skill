# 麦当劳优惠券 Skill for Claude Code

一个 Claude Code Skill，连接麦当劳中国 MCP 服务，帮你发现优惠、领取优惠券、管理券包。

## 功能特性

- 🎫 **查询优惠券** - 查看所有可领取的麦麦省优惠券
- ✨ **一键领券** - 自动领取所有优惠券
- 💼 **查看券包** - 查看已领取的优惠券
- 📅 **活动日历** - 发现正在进行和即将开始的促销活动

## 安装方式

### Claude Code 用户

将 Skill 复制到 Claude Code skills 目录：

```bash
# 克隆仓库
git clone https://github.com/ennann/mcd-skill.git

# 复制到 Claude Code skills 目录
cp -r mcd-skill ~/.claude/skills/mcdonalds-coupons
```

### 独立使用

也可以直接使用脚本，不需要 Claude Code：

```bash
# 设置 Token
export MCD_MCP_TOKEN=你的token

# 使用 Python 脚本
python scripts/mcd-mcp.py available-coupons

# 或使用 Bash 脚本
./scripts/mcd-mcp.sh available-coupons
```

## 获取 MCP Token

1. 访问 https://open.mcd.cn/mcp
2. 点击右上角 **登录**
3. 使用手机号验证登录
4. 点击 **控制台** → **激活**
5. 复制生成的 Token

## 多账号管理

支持管理多个麦当劳账号（自己的、家人的等），昵称可以随便起：

```bash
# 添加账号
python scripts/token-manager.py add 我自己 <token1>
python scripts/token-manager.py add 老妈 <token2>
python scripts/token-manager.py add 女朋友 <token3>

# 查看所有账号
python scripts/token-manager.py list

# 切换当前账号
python scripts/token-manager.py switch 老妈

# 删除账号
python scripts/token-manager.py remove 女朋友
```

Token 存储在 `~/.mcd-tokens.json`，添加一次后永久保存。

## 可用命令

| 命令 | 说明 |
|------|------|
| `available-coupons` | 查询可领取的优惠券 |
| `auto-bind-coupons` | 一键领取所有优惠券 |
| `my-coupons` | 查看已领取的优惠券 |
| `campaign-calender` | 查看活动日历 |
| `now-time-info` | 获取当前服务器时间 |

## 使用示例

### 在 Claude Code 中

直接用自然语言对话：

```
你: 有什么麦当劳优惠？
Claude: [使用 Skill 查询并展示优惠券]

你: 帮我一键领券
Claude: [领取所有可用优惠券]

你: 切换到老妈的账号，帮她也领一下
Claude: [切换账号并领券]
```

### 直接使用脚本

```bash
# 查询可领取的优惠券
python scripts/mcd-mcp.py available-coupons

# 一键领取所有优惠券
python scripts/mcd-mcp.py auto-bind-coupons

# 查看已领取的优惠券
python scripts/mcd-mcp.py my-coupons
```

## MCP 协议说明

本 Skill 使用麦当劳官方 MCP (Model Context Protocol) 服务：

- **接入地址**: `https://mcp.mcd.cn/mcp-servers/mcd-mcp`
- **协议**: Streamable HTTP + JSON-RPC 2.0
- **认证**: Authorization Header 携带 Bearer Token
- **限流**: 每分钟 600 次请求

## 文件结构

```
mcd-skill/
├── SKILL.md              # Skill 主文件 (Claude Code 读取)
├── README.md             # 本文件
└── scripts/
    ├── mcd-mcp.py        # Python 客户端
    ├── mcd-mcp.sh        # Bash 客户端
    └── token-manager.py  # 多账号管理工具
```

## 贡献

欢迎提 Issue 或 PR！一些可以改进的方向：

- 添加优惠券筛选功能
- 创建 Web UI
- 添加新券提醒通知

## 许可证

MIT

## 免责声明

本项目为非官方工具。麦当劳及相关商标归麦当劳公司所有。
