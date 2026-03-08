# Gamma PPT Skill

通过 Gamma API 生成美观 PPT 的技能。

## 配置

在使用前，需要设置环境变量 `GAMMA_API_KEY`：

```bash
# 临时设置
export GAMMA_API_KEY="sk-gamma-xxxxxxxx"

# 永久设置（添加到 ~/.bashrc）
echo 'export GAMMA_API_KEY="sk-gamma-xxxxxxxx"' >> ~/.bashrc
source ~/.bashrc
```

获取 API Key: https://gamma.app/settings

## 使用方法

### 1. 生成 PPT

```bash
# 基本用法
gamma-ppt generate "你的PPT主题内容"

# 指定幻灯片数量
gamma-ppt generate "关于AI的演讲" --cards 15

# 指定主题
gamma-ppt generate "产品发布会" --theme "Prism"

# 同时导出 PDF
gamma-ppt generate "季度汇报" --export pdf pptx
```

### 2. 查看可用主题

```bash
gamma-ppt themes
```

### 3. 查询生成状态

```bash
gamma-ppt status <generation_id>
```

## API 文档

- Base URL: `https://public-api.gamma.app/v1.0`
- 认证: `X-API-KEY` header
- 官方文档: https://developers.gamma.app

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| inputText | PPT 内容描述 | (必需) |
| format | 类型: presentation/document/webpage/social | presentation |
| textMode | generate/condense/preserve | generate |
| numCards | 幻灯片数量 | 10 |
| themeId | 主题ID | 默认主题 |
| exportAs | 导出格式: pdf/pptx | - |
| language | 语言代码 | en |
| tone | 语气: professional/fun/inspirational 等 | - |

## 返回格式

生成成功后返回：
- `gammaUrl`: Gamma 在线链接
- `generationId`: 用于查询状态
- `files`: 导出的文件URL (如果指定了exportAs)
