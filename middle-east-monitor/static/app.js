// 中东国家边界数据（简化版 GeoJSON）
const MIDDLE_EAST_COUNTRIES = {
    Iran: { center: [32.4279, 53.688], name: '伊朗' },
    Iraq: { center: [33.3152, 44.3661], name: '伊拉克' },
    Syria: { center: [34.8021, 38.9968], name: '叙利亚' },
    Israel: { center: [31.0461, 34.8516], name: '以色列' },
    Lebanon: { center: [33.8547, 35.8623], name: '黎巴嫩' },
    Jordan: { center: [30.5852, 36.2384], name: '约旦' },
    Saudi Arabia: { center: [23.8859, 45.0792], name: '沙特阿拉伯' },
    Yemen: { center: [15.5527, 48.5164], name: '也门' },
    Turkey: { center: [38.9637, 35.2433], name: '土耳其' },
    UAE: { center: [23.4241, 53.8478], name: '阿联酋' },
    Kuwait: { center: [29.3117, 47.4818], name: '科威特' },
    Qatar: { center: [25.3548, 51.1839], name: '卡塔尔' },
    Bahrain: { center: [26.0667, 50.5577], name: '巴林' },
    Oman: { center: [21.4735, 55.9754], name: '阿曼' },
    Egypt: { center: [26.8206, 30.8025], name: '埃及' },
    Palestine: { center: [31.9522, 35.2332], name: '巴勒斯坦' }
};

// 初始化地图
const map = L.map('map').setView([29.5, 45], 5);

L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
    subdomains: 'abcd',
    maxZoom: 19
}).addTo(map);

// 导弹攻击标记图标
const missileIcon = L.divIcon({
    className: 'missile-marker',
    html: '<div style="background: #f44336; width: 20px; height: 20px; border-radius: 50%; border: 2px solid #fff; display: flex; align-items: center; justify-content: center;">💥</div>',
    iconSize: [24, 24],
    iconAnchor: [12, 12]
});

// 加载数据
async function loadData() {
    try {
        const response = await fetch('/api/data');
        const data = await response.json();
        updateMap(data.countries);
        updateOilPrice(data.oil);
        updateNews(data.news);
        updateLastTime(data.lastUpdate);
    } catch (error) {
        console.error('加载数据失败:', error);
        // 使用模拟数据
        loadMockData();
    }
}

// 更新地图标记
function updateMap(countries) {
    // 清除现有标记
    map.eachLayer(layer => {
        if (layer instanceof L.Marker) {
            map.removeLayer(layer);
        }
    });

    Object.entries(countries).forEach(([name, info]) => {
        const country = MIDDLE_EAST_COUNTRIES[name];
        if (!country) return;

        const marker = L.marker(country.center, { icon: missileIcon }).addTo(map);
        
        const attacks = info.missileAttacks || 0;
        const casualties = info.casualties || 0;
        
        let severityClass = 'warning';
        if (casualties > 1000) severityClass = 'danger';
        
        const popupContent = `
            <div class="country-info">
                <h4>${country.name}</h4>
                <div class="stat">
                    <span class="stat-label">导弹攻击:</span>
                    <span class="stat-value danger">${attacks} 次</span>
                </div>
                <div class="stat">
                    <span class="stat-label">伤亡人数:</span>
                    <span class="stat-value ${severityClass}">${casualties.toLocaleString()}</span>
                </div>
            </div>
        `;
        
        marker.bindPopup(popupContent);
    });
}

// 更新油价信息
function updateOilPrice(oil) {
    if (!oil) return;
    
    document.getElementById('wtiPrice').textContent = oil.wti?.price || '--';
    document.getElementById('brentPrice').textContent = oil.brent?.price || '--';
    
    updateChange('wtiChange', oil.wti?.change);
    updateChange('brentChange', oil.brent?.change);
}

function updateChange(elementId, change) {
    const el = document.getElementById(elementId);
    if (!change) {
        el.textContent = '--';
        el.className = 'change';
        return;
    }
    
    const isPositive = change >= 0;
    el.textContent = (isPositive ? '+' : '') + change + '%';
    el.className = 'change ' + (isPositive ? 'positive' : 'negative');
}

// 更新新闻列表
function updateNews(news) {
    const newsList = document.getElementById('newsList');
    
    if (!news || news.length === 0) {
        newsList.innerHTML = '<div class="news-loading">暂无新闻</div>';
        return;
    }
    
    newsList.innerHTML = news.map(item => `
        <div class="news-item" onclick="window.open('${item.url}', '_blank')">
            <div class="news-title">${item.title}</div>
            <div class="news-meta">
                <span class="news-source">${item.source}</span>
                <span class="news-time">${item.time}</span>
            </div>
        </div>
    `).join('');
}

// 更新时间显示
function updateLastTime(timestamp) {
    const el = document.getElementById('lastUpdate');
    if (timestamp) {
        const date = new Date(timestamp);
        el.textContent = date.toLocaleString('zh-CN');
    } else {
        el.textContent = new Date().toLocaleString('zh-CN');
    }
}

// 加载模拟数据（当API不可用时）
function loadMockData() {
    const mockData = {
        countries: {
            Israel: { missileAttacks: 1523, casualties: 8432 },
            Lebanon: { missileAttacks: 892, casualties: 2341 },
            Syria: { missileAttacks: 456, casualties: 1234 },
            Iraq: { missileAttacks: 234, casualties: 567 },
            Iran: { missileAttacks: 89, casualties: 234 },
            Yemen: { missileAttacks: 167, casualties: 456 },
            Palestine: { missileAttacks: 2345, casualties: 12345 }
        },
        oil: {
            wti: { price: '$78.42', change: 2.34 },
            brent: { price: '$82.15', change: 1.87 }
        },
        news: [
            { title: '以色列继续对加沙地带进行军事打击，造成重大人员伤亡', source: 'BBC中文', time: '2小时前', url: 'https://www.bbc.com/zhongwen/simp' },
            { title: '伊朗警告将对该地区最新袭击事件进行报复', source: '路透社', time: '3小时前', url: 'https://www.reuters.com' },
            { title: '国际油价因中东局势紧张上涨超过2%', source: '新华社', time: '4小时前', url: 'http://www.xinhuanet.com' },
            { title: '联合国呼吁各方保持克制，避免冲突升级', source: 'Al Jazeera', time: '5小时前', url: 'https://www.aljazeera.com' },
            { title: '美国增加在该地区的军事部署', source: 'BBC中文', time: '6小时前', url: 'https://www.bbc.com/zhongwen/simp' }
        ],
        lastUpdate: new Date().toISOString()
    };
    
    updateMap(mockData.countries);
    updateOilPrice(mockData.oil);
    updateNews(mockData.news);
    updateLastTime(mockData.lastUpdate);
}

// 初始加载
loadData();

// 每5分钟刷新一次（测试用，生产环境改为1小时）
setInterval(loadData, 5 * 60 * 1000);
