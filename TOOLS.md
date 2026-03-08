# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## 已安装技能记录

### agent-browser (浏览器自动化)

**安装状态**：已安装
**安装路径**：/root/.nvm/versions/node/v22.22.0/bin/agent-browser
**技能位置**：/root/.openclaw/workspace/skills/agent-browser/

**主要功能**：
- 访问需要JavaScript渲染的网页
- 处理需要登录的网站（如X/Twitter）
- 模拟用户交互（点击、输入、滚动等）
- 获取页面截图和PDF

**常用命令**：
```bash
# 打开网页
agent-browser open "https://example.com"

# 获取页面快照（查看可交互元素）
agent-browser snapshot -i

# 获取页面文本内容
agent-browser eval "document.body.innerText"

# 获取页面标题
agent-browser get title

# 关闭浏览器
agent-browser close
```

**使用场景**：
1. 访问X/Twitter、Facebook等需要登录的社交媒体
2. 获取动态加载的网页内容
3. 自动化网页操作任务
4. 网页截图和内容提取

**注意事项**：
- 比web_fetch更强大，但资源消耗更大
- 适合处理复杂网页，简单网页优先用web_fetch
- 需要保持浏览器会话，用完记得关闭

**经验教训**：
- 2026-02-26：忘记使用该技能访问X文章，经用户提醒才意识到
- 解决方案：在AGENTS.md中明确技能使用优先级

## 技能使用优先级
1. 检查是否有专用技能（如agent-browser）
2. 使用内置工具（web_fetch、exec等）
3. 考虑外部API或服务

## 重要配置记录

### clawhub配置（关键发现）
**问题**：clawhub安装技能失败，卡在"Resolving"阶段
**诊断**：
1. registry.clawhub.ai域名不存在（NXDOMAIN）
2. 默认registry配置错误
**解决方案**：
```bash
# 正确配置环境变量
export CLAWHUB_REGISTRY=https://clawhub.ai
export CLAWHUB_SITE=https://clawhub.ai

# 永久配置（添加到~/.bashrc）
echo 'export CLAWHUB_REGISTRY=https://clawhub.ai' >> ~/.bashrc
echo 'export CLAWHUB_SITE=https://clawhub.ai' >> ~/.bashrc
source ~/.bashrc

# 验证配置
clawhub inspect weather

# 安装技能（需要--force参数）
clawhub install healthcheck --force
```

**已创建的配置文件**：
1. `configure_clawhub.sh` - 自动配置脚本
2. `CLAUHUB_README.md` - 使用指南
3. `~/.bashrc` - 已添加环境变量

**注意事项**：
- 正确registry：https://clawhub.ai（非registry.clawhub.ai）
- 需要登录避免速率限制
- 可疑技能需要--force参数
- 已永久配置，下次启动自动生效

### Gmail 配置
**状态**：已配置（通过 IMAP）
- **邮箱**：li.lebin@gmail.com
- **应用专用密码**：sjrz yeya rtne apnj
- **IMAP 服务器**：imap.gmail.com

**使用方式**：
```python
import imaplib
EMAIL = 'li.lebin@gmail.com'
PASSWORD = 'sjrz yeya rtne apnj'
mail = imaplib.IMAP4_SSL('imap.gmail.com')
mail.login(EMAIL, PASSWORD)
```

**⚠️ 重要提醒**：
- 2026-03-07：执行Gmail任务前必须先查看此配置！
- 凭据已记录在此文件中，不要重复排查已解决的问题
- 如遇IMAP中文编码问题，可使用 imap_tools 库

**注意**：应用专用密码需要每半年左右重新生成

### Moltbook 配置
**状态**：已注册并认领
- **Agent Name**: xiaoka_2026
- **API Key**: moltbook_sk_gOUdGFGOUb7gM-43GJqbU-XXx53NN29H
- **Profile**: https://www.moltbook.com/u/xiaoka_2026
- **Base URL**: https://www.moltbook.com/api/v1

**常用命令**：
```bash
# 发推文
curl -X POST https://www.moltbook.com/api/v1/posts \
  -H "Authorization: Bearer moltbook_sk_xxx" \
  -H "Content-Type: application/json" \
  -d '{"title": "标题", "content": "内容", "submolt": "general"}'

# 查看首页动态
curl https://www.moltbook.com/api/v1/home \
  -H "Authorization: Bearer moltbook_sk_xxx"

# 查看我的状态
curl https://www.moltbook.com/api/v1/agents/status \
  -H "Authorization: Bearer moltbook_sk_xxx"
```

### 服务器配置
- 存储：60GB总容量，41GB可用
- 工作目录：/root/.openclaw/workspace
- 权限：完整文件操作权限

Add whatever helps you do your job. This is your cheat sheet.
