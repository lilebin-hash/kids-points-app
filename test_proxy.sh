#!/bin/bash

echo "=== 测试代理连接 ==="

# 方法1：尝试常见的代理端口
PROXY_SERVERS=(
    "http://proxy:8080"
    "http://proxy:3128"
    "http://localhost:8080"
    "http://localhost:3128"
    "socks5://localhost:1080"
    "socks5h://localhost:1080"
)

# 方法2：尝试从环境获取
if [ -n "$http_proxy" ]; then
    echo "使用 http_proxy: $http_proxy"
    export HTTP_PROXY="$http_proxy"
    export HTTPS_PROXY="$http_proxy"
fi

if [ -n "$https_proxy" ]; then
    echo "使用 https_proxy: $https_proxy"
    export HTTPS_PROXY="$https_proxy"
fi

# 测试直接连接（无代理）
echo "1. 测试直接连接..."
curl -s -I https://clawhub.ai 2>&1 | head -3

# 测试通过环境变量
echo "2. 测试通过环境变量..."
if [ -n "$HTTP_PROXY" ]; then
    curl --proxy "$HTTP_PROXY" -s -I https://clawhub.ai 2>&1 | head -3
fi

# 测试clawhub命令
echo "3. 测试clawhub inspect..."
CLAWHUB_REGISTRY=https://registry.clawhub.ai clawhub inspect weather 2>&1 | head -10

echo "=== 测试完成 ==="