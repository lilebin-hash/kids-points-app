#!/bin/bash

# ============================================
# ClawHub 配置脚本
# 用于解决clawhub连接问题
# 创建时间: 2026-02-28
# ============================================

echo "🔧 配置 ClawHub 环境..."

# 1. 设置正确的环境变量
echo "1. 设置环境变量..."
export CLAWHUB_REGISTRY=https://clawhub.ai
export CLAWHUB_SITE=https://clawhub.ai

# 2. 永久保存到bashrc（可选）
echo "2. 添加到 ~/.bashrc（可选）..."
if ! grep -q "CLAWHUB_REGISTRY" ~/.bashrc 2>/dev/null; then
    echo "" >> ~/.bashrc
    echo "# ClawHub 配置（自动添加）" >> ~/.bashrc
    echo "export CLAWHUB_REGISTRY=https://clawhub.ai" >> ~/.bashrc
    echo "export CLAWHUB_SITE=https://clawhub.ai" >> ~/.bashrc
    echo "✅ 已添加到 ~/.bashrc"
else
    echo "⚠️  环境变量已存在于 ~/.bashrc"
fi

# 3. 创建配置文件
echo "3. 创建配置文件..."
mkdir -p ~/.clawhub
cat > ~/.clawhub/config.json << EOF
{
  "registry": "https://clawhub.ai",
  "site": "https://clawhub.ai",
  "configuredAt": "$(date -Iseconds)"
}
EOF

# 4. 验证配置
echo "4. 验证配置..."
echo "当前环境变量:"
echo "  CLAWHUB_REGISTRY=$CLAWHUB_REGISTRY"
echo "  CLAWHUB_SITE=$CLAWHUB_SITE"

# 5. 测试连接
echo "5. 测试连接..."
echo "测试命令: clawhub inspect weather"
clawhub inspect weather 2>&1 | head -10

echo ""
echo "✅ ClawHub 配置完成！"
echo ""
echo "📋 使用说明:"
echo "1. 每次使用前运行: source ~/.bashrc"
echo "2. 或直接运行: export CLAWHUB_REGISTRY=https://clawhub.ai"
echo "3. 安装技能: clawhub install <skill> --force"
echo ""
echo "⚠️  注意:"
echo "- 某些技能可能需要 --force 参数"
echo "- 如果遇到速率限制，需要登录: clawhub login"
echo "- registry.clawhub.ai 域名不存在，使用 https://clawhub.ai"