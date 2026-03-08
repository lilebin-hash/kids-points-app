#!/bin/bash

echo "=== 测试不同的registry URL ==="

REGISTRY_URLS=(
    "https://registry.clawhub.ai"
    "https://api.clawhub.ai"
    "https://clawhub.ai/api"
    "https://clawhub.ai/api/v1"
    "http://registry.clawhub.ai"
)

for url in "${REGISTRY_URLS[@]}"; do
    echo "测试: $url"
    CLAWHUB_REGISTRY="$url" clawhub inspect weather 2>&1 | grep -E "(Fetching|Error|weather|Summary)" | head -5
    echo "---"
done

echo "=== 测试curl直接访问 ==="
for url in "${REGISTRY_URLS[@]}"; do
    echo "curl测试: $url"
    curl -s -I "$url" 2>&1 | head -3
    echo "---"
done