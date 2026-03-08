#!/bin/bash

echo "=== OpenClaw 配置验证 ==="
echo ""

# 1. 检查配置文件
echo "1. 检查配置文件语法..."
python3 -m json.tool /root/.openclaw/openclaw.json > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "   ✅ openclaw.json 语法正确"
else
    echo "   ❌ openclaw.json 语法错误"
fi

# 2. 检查memoryFlush配置
echo ""
echo "2. 检查memoryFlush配置..."
if grep -q '"memoryFlush"' /root/.openclaw/openclaw.json; then
    echo "   ✅ memoryFlush 配置存在"
    grep -A2 '"memoryFlush"' /root/.openclaw/openclaw.json
else
    echo "   ❌ memoryFlush 配置不存在"
fi

# 3. 检查子Agent配置
echo ""
echo "3. 检查子Agent配置..."
if grep -q '"subagents"' /root/.openclaw/openclaw.json; then
    echo "   ✅ subagents 配置存在"
    grep -A3 '"subagents"' /root/.openclaw/openclaw.json
else
    echo "   ❌ subagents 配置不存在"
fi

# 4. 检查memorySearch配置
echo ""
echo "4. 检查memorySearch配置..."
if grep -q '"memorySearch"' /root/.openclaw/openclaw.json; then
    echo "   ✅ memorySearch 配置存在"
    grep -A5 '"memorySearch"' /root/.openclaw/openclaw.json | head -6
else
    echo "   ❌ memorySearch 配置不存在"
fi

# 5. 检查相关文件
echo ""
echo "5. 检查相关文档文件..."
files=(
    "/root/.openclaw/workspace/AGENTS.md"
    "/root/.openclaw/workspace/memory/lessons.md"
    "/root/.openclaw/workspace/memory/配置更新记录.md"
    "/root/.openclaw/workspace/memory/2026-02-27.md"
    "/root/.openclaw/workspace/TOOLS.md"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "   ✅ $(basename "$file") 存在"
    else
        echo "   ❌ $(basename "$file") 不存在"
    fi
done

echo ""
echo "=== 配置验证完成 ==="
echo ""
echo "重要提醒："
echo "1. memorySearch 需要配置 SiliconFlow API Key"
echo "2. 重启OpenClaw使配置生效：openclaw restart"
echo "3. 测试memoryFlush：进行长对话观察是否触发"