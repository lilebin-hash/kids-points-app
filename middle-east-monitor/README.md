# 🌍 中东局势实时监控

一个展示中东地区冲突数据、油价和新闻的实时监控网页。

## 本地运行

```bash
cd scripts
python3 server.py
# 访问 http://localhost:8888
```

## 部署到 Cloudflare Workers（免费外网访问）

### 前置条件
1. 注册 [Cloudflare](https://cloudflare.com)
2. 安装 Wrangler CLI: `npm install -g wrangler`
3. 登录: `wrangler login`

### 部署
```bash
wrangler deploy
```

部署后会得到一个 `*.workers.dev` 域名，可直接外网访问。

## 功能

- 🗺️ **交互式地图**: 点击标记查看各国导弹攻击和伤亡数据
- 📰 **实时新闻**: 右侧显示最新中东局势新闻（中文摘要）
- 🛢️ **油价走势**: WTI 和布伦特原油价格及涨跌幅
- 🔄 **自动更新**: 每小时更新数据（模拟数据，待接入真实API）

## 数据来源

- 冲突数据: ACLED, ISW, 联合国人道主义事务协调厅
- 油价数据: EIA, OilPriceAPI
- 新闻: 路透社, BBC, Al Jazeera, 新华社

## 技术栈

- 前端: Leaflet.js (地图), 原生 JavaScript
- 后端: Python HTTP 服务器 (本地) / Cloudflare Workers (部署)
- 数据: JSON 格式，定时更新
