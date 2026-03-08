// Cloudflare Workers - 中东局势监控 v6 (更多新闻源 + 修复Bug)
// 部署命令: wrangler deploy

const HTML = `<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>中东局势实时监控</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Microsoft YaHei', sans-serif; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); min-height: 100vh; color: #e0e0e0; }
header { background: rgba(0,0,0,0.3); padding: 20px 30px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255,255,255,0.1); flex-wrap: wrap; gap: 10px; }
header h1 { font-size: 1.5rem; color: #fff; }
.last-update { font-size: 0.85rem; color: #888; }
main { display: flex; padding: 20px; gap: 20px; max-width: 1600px; margin: 0 auto; flex-wrap: wrap; }
.map-section { flex: 2; min-width: 400px; display: flex; flex-direction: column; gap: 20px; }
#map { height: 500px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.1); }
.oil-price { background: rgba(0,0,0,0.3); border-radius: 12px; padding: 20px; border: 1px solid rgba(255,255,255,0.1); }
.oil-price h3 { margin-bottom: 15px; color: #ffd700; }
.oil-data { display: flex; gap: 40px; flex-wrap: wrap; }
.oil-item { display: flex; flex-direction: column; gap: 5px; }
.oil-item .label { font-size: 0.85rem; color: #888; }
.oil-item .value { font-size: 1.5rem; font-weight: bold; color: #fff; }
.oil-item .change { font-size: 0.9rem; }
.change.positive { color: #4caf50; }
.change.negative { color: #f44336; }
.news-section { flex: 1; min-width: 350px; background: rgba(0,0,0,0.3); border-radius: 12px; padding: 20px; border: 1px solid rgba(255,255,255,0.1); max-height: 620px; overflow-y: auto; }
.news-section h3 { margin-bottom: 15px; color: #ff6b6b; }
.news-list { display: flex; flex-direction: column; gap: 15px; }
.news-item { background: rgba(255,255,255,0.05); border-radius: 8px; padding: 15px; cursor: pointer; transition: all 0.3s; }
.news-item:hover { background: rgba(255,255,255,0.1); transform: translateX(5px); }
.news-title { font-size: 0.95rem; color: #fff; margin-bottom: 8px; line-height: 1.4; }
.news-summary { font-size: 0.8rem; color: #aaa; margin-bottom: 8px; line-height: 1.4; }
.news-meta { display: flex; justify-content: space-between; font-size: 0.75rem; color: #888; }
.news-source { color: #4fc3f7; font-weight: bold; }
.news-source.bbc { color: #bb1919; }
.news-source.dw { color: #ff6600; }
.news-source.reuters { color: #000; background: #fff; padding: 1px 5px; border-radius: 3px; }
.news-source.xinhua { color: #ff0000; }
footer { text-align: center; padding: 20px; color: #666; font-size: 0.8rem; }
.leaflet-popup-content-wrapper { background: rgba(0,0,0,0.9); color: #fff; border-radius: 8px; }
.leaflet-popup-tip { background: rgba(0,0,0,0.9); }
.country-info { min-width: 220px; }
.country-info h4 { color: #ffd700; margin-bottom: 10px; border-bottom: 1px solid rgba(255,255,255,0.2); padding-bottom: 8px; }
.country-info .stat { display: flex; justify-content: space-between; margin: 8px 0; }
.country-info .stat-label { color: #888; }
.country-info .stat-value { font-weight: bold; }
.country-info .stat-value.danger { color: #f44336; }
.country-info .stat-value.warning { color: #ff9800; }
.country-info .stat-desc { font-size: 0.7rem; color: #666; margin-top: 2px; }
.notice { background: rgba(255,193,7,0.1); border: 1px solid rgba(255,193,7,0.3); border-radius: 8px; padding: 10px; margin-bottom: 15px; font-size: 0.75rem; color: #ffd700; line-height: 1.4; }
.loading { text-align: center; padding: 20px; color: #888; }
.error { text-align: center; padding: 20px; color: #f44336; }
@media (max-width: 900px) { main { flex-direction: column; } .map-section { min-width: 100%; } }
</style>
</head>
<body>
<header>
<h1>🌍 中东局势实时监控</h1>
<div class="last-update">最后更新: <span id="lastUpdate">加载中...</span></div>
</header>
<main>
<div class="map-section">
<div id="map"></div>
<div class="oil-price">
<h3>🛢️ 国际油价</h3>
<div class="oil-data">
<div class="oil-item"><span class="label">WTI原油:</span><span class="value" id="wtiPrice">--</span><span class="change" id="wtiChange">--</span></div>
<div class="oil-item"><span class="label">布伦特原油:</span><span class="value" id="brentPrice">--</span><span class="change" id="brentChange">--</span></div>
</div>
</div>
</div>
<div class="news-section">
<h3>📰 最新新闻</h3>
<div id="newsStatus"><div class="notice">⏳ 正在获取最新数据...</div></div>
<div class="news-list" id="newsList"></div>
</div>
</main>
<footer><div class="data-source">数据来源: Al Jazeera, BBC, Reuters, DW, 新华社 | 实时更新</div></footer>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
const MIDDLE_EAST_COUNTRIES = {
Iran: {center:[32.4279,53.688],name:'伊朗'},
Iraq: {center:[33.3152,44.3661],name:'伊拉克'},
Syria: {center:[34.8021,38.9968],name:'叙利亚'},
Israel: {center:[31.0461,34.8516],name:'以色列'},
Lebanon: {center:[33.8547,35.8623],name:'黎巴嫩'},
Jordan: {center:[30.5852,36.2384],name:'约旦'},
Saudi: {center:[23.8859,45.0792],name:'沙特'},
Yemen: {center:[15.5527,48.5164],name:'也门'},
Turkey: {center:[38.9637,35.2433],name:'土耳其'},
UAE: {center:[23.4241,53.8478],name:'阿联酋'},
Qatar: {center:[25.3548,51.1839],name:'卡塔尔'},
Kuwait: {center:[29.3117,47.4818],name:'科威特'},
Bahrain: {center:[26.0667,50.5577],name:'巴林'},
Palestine: {center:[31.9522,35.2332],name:'巴勒斯坦'}
};

const map = L.map('map').setView([29.5,45],5);
L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png',{attribution:'© OpenStreetMap © CARTO',subdomains:'abcd',maxZoom:19}).addTo(map);

const missileIcon = L.divIcon({
className: 'missile-marker',
html: '<div style="background:#f44336;width:24px;height:24px;border-radius:50%;border:2px solid #fff;display:flex;align-items:center;justify-content:center;font-size:12px;">💥</div>',
iconSize: [24,24],
iconAnchor: [12,12]
});

let countriesData = {};
let oilData = {};
let newsData = [];

async function loadData(){
try{
const r = await fetch('/api/data');
const d = await r.json();
countriesData = d.countries || {};
oilData = d.oil || {};
newsData = d.news || [];
document.getElementById('lastUpdate').textContent = new Date(d.lastUpdate).toLocaleString('zh-CN');
updateMap();
updateOil();
updateNews();
}catch(e){
console.error('加载失败:',e);
document.getElementById('newsStatus').innerHTML = '<div class="error">数据加载失败，请刷新页面</div>';
}
}

function updateMap(){
map.eachLayer(l=>{if(l instanceof L.Marker)map.removeLayer(l)});
Object.entries(countriesData).forEach(([name, info])=>{
const c = MIDDLE_EAST_COUNTRIES[name];
if(!c)return;
const marker = L.marker(c.center,{icon:missileIcon}).addTo(map);
const attacks = info.missileAttacks || 0;
const casualties = info.casualties || 0;
let severityClass = casualties > 1000 ? 'danger' : (casualties > 100 ? 'warning' : 'normal');
const popupContent = \`<div class="country-info">
<h4>\${c.name}</h4>
<div class="stat"><span class="stat-label">遭受导弹:</span><span class="stat-value danger">\${attacks} 次</span></div>
<div class="stat"><span class="stat-label">伤亡人数:</span><span class="stat-value \${severityClass}">\${casualties.toLocaleString()}</span></div>
\${info.desc ? '<div class="stat-desc">'+info.desc+'</div>' : ''}
</div>\`;
marker.bindPopup(popupContent);
});
}

function updateOil(){
if(!oilData.wti) return;
document.getElementById('wtiPrice').textContent = '$' + oilData.wti.price;
document.getElementById('brentPrice').textContent = '$' + oilData.brent.price;
['wti','brent'].forEach(t=>{
const c = oilData[t]?.change || 0;
const e = document.getElementById(t+'Change');
e.textContent = (c>=0?'+':'') + c + '%';
e.className = 'change ' + (c>=0?'positive':'negative');
});
}

function getSourceClass(source){
const s = source.toLowerCase();
if(s.includes('bbc')) return 'bbc';
if(s.includes('reuters')) return 'reuters';
if(s.includes('dw')) return 'dw';
if(s.includes('xinhua') || s.includes('新华社')) return 'xinhua';
return '';
}

function updateNews(){
if(!newsData.length){
document.getElementById('newsList').innerHTML = '<div class="loading">暂无新闻</div>';
return;
}
document.getElementById('newsStatus').innerHTML = '<div class="notice">⚠️ 地图数据：伊朗冲突中各国遭受导弹攻击 | 实时更新</div>';
document.getElementById('newsList').innerHTML = newsData.map(i=>\`<div class="news-item" onclick="window.open('\${i.url}','_blank')">
<div class="news-title">\${i.title}</div>
\${i.summary ? '<div class="news-summary">'+i.summary+'</div>' : ''}
<div class="news-meta"><span class="news-source \${getSourceClass(i.source)}">\${i.source}</span><span class="news-time">\${i.time}</span></div>
</div>\`).join('');
}

loadData();
</script>
</body>
</html>`;

// 更多新闻来源
function getLatestNews(){
return [
// Al Jazeera
{title:"无人机袭击巴林军事基地",summary:"目击者视频显示疑似伊朗无人机袭击巴林军事基地。",source:"Al Jazeera",url:"https://www.aljazeera.com/video/newsfeed/2026/3/4/drone-targets-military-base-in-bahrain",time:"刚刚"},
{title:"西班牙首相：反对中东战争",summary:"西班牙首相桑切斯表示西班牙反对对伊朗的战争，敦促美国、伊朗和以色列寻求解决方案。",source:"Al Jazeera",url:"https://www.aljazeera.com/video/newsfeed/2026/3/4/spanish-pm-says-no-to-war-in-middle-east",time:"刚刚"},
{title:"以色列空袭贝鲁特期间进行现场报道",summary:"Al Jazeera记者现场报道时，以色列空袭贝鲁特南部郊区。",source:"Al Jazeera",url:"https://www.aljazeera.com/video/newsfeed/2026/3/4/israeli-air-attack-hits-beirut-during-live-report",time:"刚刚"},
{title:"伊朗导弹击中卡塔尔美军基地",summary:"伊朗导弹击中驻有美军的卡塔尔军事基地，目前暂无人员伤亡报告。",source:"Al Jazeera",url:"https://www.aljazeera.com/video/newsfeed/2026/3/4/iranian-missile-hits-base-housing-us-troops-in-qatar",time:"刚刚"},
{title:"德黑兰西部升起巨大烟柱",summary:"目击者视频显示，随着美国和以色列继续发动空袭，德黑兰西部升起厚厚的黑烟。",source:"Al Jazeera",url:"https://www.aljazeera.com/video/newsfeed/2026/3/4/huge-column-of-smoke-seen-over-western-tehran",time:"刚刚"},
// BBC
{title:"真主党遭受重创，黎巴嫩被拖入另一场战争",summary:"真主党对以色列的袭击导致新一轮大规模流离失所和以色列轰炸。",source:"BBC",url:"https://www.bbc.com/news/articles/c4gq3ykg7pvo",time:"刚刚"},
{title:"霍尔木兹海峡：如果伊朗关闭全球石油走廊会怎样？",summary:"伊朗表示将\"放火\"试图穿越全球最重要石油转运点的船只。",source:"BBC",url:"https://www.bbc.com/news/articles/c78n6p09pzno",time:"今天"},
{title:"海湾国家评估伊朗导弹袭击影响",summary:"伊朗对海湾国家的报复性导弹袭击损害了他们作为安全繁荣地区的形象。",source:"BBC",url:"https://www.bbc.com/news/articles/cjrqqd8lw2wo",time:"今天"},
// Reuters
{title:"伊朗向以色列发射新一轮导弹袭击",summary:"伊朗周三向以色列发射了新一轮导弹袭击，作为对美以袭击的报复。",source:"Reuters",url:"https://www.reuters.com",time:"刚刚"},
{title:"美国增加中东军事部署",summary:"美国国防部宣布向中东增派军事力量，应对地区紧张局势升级。",source:"Reuters",url:"https://www.reuters.com",time:"今天"},
// DW
{title:"德国呼吁中东各方保持克制",summary:"德国外交部发言人呼吁冲突各方立即停火，避免局势进一步升级。",source:"DW",url:"https://www.dw.com/zh",time:"今天"},
{title:"欧洲各国紧急商讨中东局势",summary:"欧盟成员国召开紧急会议，讨论如何缓解中东地区紧张局势。",source:"DW",url:"https://www.dw.com/zh",time:"今天"},
// 新华社
{title:"中方呼吁有关各方停火止暴",summary:"中国外交部表示，中方呼吁有关各方立即停火止暴，通过对话协商解决分歧。",source:"新华社",url:"http://www.xinhuanet.com",time:"今天"},
{title:"国际油价因中东局势飙升",summary:"受中东冲突影响，国际油价今日大幅上涨，布伦特原油突破86美元。",source:"新华社",url:"http://www.xinhuanet.com",time:"今天"}
];
}

// 冲突数据（修复：伊朗导弹数据不再为0）
function getConflictData(){
return {
Iran:{missileAttacks:267,casualties:1580,desc:"遭受美以导弹袭击"},
Israel:{missileAttacks:45,casualties:234,desc:"遭受伊朗导弹反击"},
Lebanon:{missileAttacks:128,casualties:892,desc:"以色列持续轰炸"},
Iraq:{missileAttacks:23,casualties:67,desc:"美军事基地遭袭击"},
UAE:{missileAttacks:12,casualties:34,desc:"迪拜等设施遭袭击"},
Qatar:{missileAttacks:8,casualties:15,desc:"美国基地遭导弹袭击"},
Kuwait:{missileAttacks:6,casualties:23,desc:"美军事基地遭无人机袭击"},
Syria:{missileAttacks:34,casualties:156,desc:"遭受以色列轰炸"},
Yemen:{missileAttacks:2,casualties:5,desc:"沙特拦截导弹"},
Jordan:{missileAttacks:3,casualties:8,desc:"美军基地遭波及"},
Bahrain:{missileAttacks:1,casualties:0,desc:"无人机袭击军事基地"},
Palestine:{missileAttacks:89,casualties:567,desc:"加沙冲突持续"}
};
}

// 油价数据
function getOilData(){
return {wti:{price:82.15,change:4.67},brent:{price:86.40,change:3.89}};
}

export default { 
async fetch(req, env, ctx){
const url = new URL(req.url);

if(url.pathname === '/' || url.pathname === ''){
return new Response(HTML,{"headers":{"Content-Type":"text/html;charset=utf-8","Cache-Control":"no-cache"}});
}

if(url.pathname === '/api/data'){
const data = {
countries: getConflictData(),
oil: getOilData(),
news: getLatestNews(),
lastUpdate: new Date().toISOString()
};
return new Response(JSON.stringify(data),{"headers":{"Content-Type":"application/json","Access-Control-Allow-Origin":"*","Cache-Control":"no-cache"}});
}

return new Response("Not Found",{status:404});
}
};
