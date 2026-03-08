# ClawHub 配置与使用指南

## 🎯 问题背景
ClawHub 默认使用 `registry.clawhub.ai` 作为registry，但该域名不存在（NXDOMAIN），导致技能安装失败。

## 🔧 解决方案
使用正确的registry: `https://clawhub.ai`

## ⚡ 快速配置

### 方法1：临时设置（当前会话）
```bash
export CLAWHUB_REGISTRY=https://clawhub.ai
export CLAWHUB_SITE=https://clawhub.ai
```

### 方法2：永久设置（推荐）
```bash
# 运行配置脚本
./configure_clawhub.sh

# 或手动添加到 ~/.bashrc
echo 'export CLAWHUB_REGISTRY=https://clawhub.ai' >> ~/.bashrc
echo 'export CLAWHUB_SITE=https://clawhub.ai' >> ~/.bashrc
source ~/.bashrc
```

### 方法3：创建配置文件
```bash
mkdir -p ~/.clawhub
cat > ~/.clawhub/config.json << EOF
{
  "registry": "https://clawhub.ai",
  "site": "https://clawhub.ai"
}
EOF
```

## 🚀 使用命令

### 验证配置
```bash
# 检查环境变量
echo $CLAWHUB_REGISTRY
echo $CLAWHUB_SITE

# 测试连接
clawhub inspect weather
```

### 搜索技能
```bash
# 搜索技能（可能受速率限制）
clawhub search <关键词>
```

### 安装技能
```bash
# 安装技能（需要--force参数）
clawhub install <skill-name> --force

# 示例：安装healthcheck
clawhub install healthcheck --force
```

### 更新技能
```bash
# 更新已安装技能
clawhub update <skill-name>

# 更新所有技能
clawhub update
```

### 登录（避免速率限制）
```bash
# 获取API token（需要在有浏览器的机器上运行）
clawhub login

# 使用token登录（在服务器上）
clawhub login --token <your-token>
```

## 📋 常见问题

### Q: 为什么需要--force参数？
A: 某些技能被标记为可疑，需要--force参数强制安装。

### Q: 遇到"Rate limit exceeded"怎么办？
A: 这是API速率限制，需要：
1. 等待一段时间再试
2. 登录获取API token
3. 使用代理更换IP

### Q: 如何确认配置正确？
A: 运行 `clawhub inspect weather`，如果能看到技能信息说明配置正确。

### Q: 为什么registry.clawhub.ai不存在？
A: 这是clawhub的配置错误，正确的registry是 `https://clawhub.ai`。

## 🗂️ 相关文件
- `configure_clawhub.sh` - 自动配置脚本
- `TOOLS.md` - 工具配置记录
- `memory/2026-02-27.md` - 问题诊断记录
- `MEMORY.md` - 核心记忆记录

## 📅 配置历史
- **2026-02-27**: 发现registry.clawhub.ai域名不存在
- **2026-02-27**: 找到正确registry: https://clawhub.ai
- **2026-02-28**: 创建配置脚本和文档

---

**记住**: 正确的registry是 `https://clawhub.ai`，不是 `registry.clawhub.ai`！