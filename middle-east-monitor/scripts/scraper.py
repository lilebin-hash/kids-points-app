#!/usr/bin/env python3
"""
中东局势监控 - 数据抓取脚本 v2
使用免费 API + 网页抓取
"""

import json
import re
from datetime import datetime
from pathlib import Path
import urllib.request
import urllib.error
import ssl

PROJECT_ROOT = Path(__file__).parent.parent
DATA_FILE = PROJECT_ROOT / 'data' / 'data.json'

# 模拟数据（当无法获取真实数据时使用）
DEFAULT_COUNTRIES = {
    "Israel": {"missileAttacks": 1523, "casualties": 8432},
    "Lebanon": {"missileAttacks": 892, "casualties": 2341},
    "Syria": {"missileAttacks": 456, "casualties": 1234},
    "Iraq": {"missileAttacks": 234, "casualties": 567},
    "Iran": {"missileAttacks": 89, "casualties": 234},
    "Yemen": {"missileAttacks": 167, "casualties": 456},
    "Palestine": {"missileAttacks": 2345, "casualties": 12345},
    "Jordan": {"missileAttacks": 12, "casualties": 34},
    "Turkey": {"missileAttacks": 5, "casualties": 15}
}


def fetch_url(url: str, timeout: int = 10) -> str:
    """获取网页内容"""
    try:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        req = urllib.request.Request(
            url,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
        )
        
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        print(f"获取 {url} 失败: {e}")
        return ""


def get_oil_prices() -> dict:
    """获取油价 - 使用 Yahoo Finance"""
    try:
        # Yahoo Finance API
        url = "https://query1.finance.yahoo.com/v8/finance/chart/USO?interval=1d"
        content = fetch_url(url)
        
        if content:
            # 解析 JSON 响应（简化版）
            # 实际需要完整解析
            pass
    except Exception as e:
        print(f"获取油价失败: {e}")
    
    # 返回模拟数据
    return {
        "wti": {"price": 78.42, "change": 2.34},
        "brent": {"price": 82.15, "change": 1.87}
    }


def get_conflict_data() -> dict:
    """获取冲突数据 - 抓取 BBC/Reuters 战报"""
    # 这里可以抓取：
    # - BBC: https://www.bbc.com/news/world-middle-east
    # - Reuters: https://www.reuters.com/world/middle-east/
    # - ISW: https://www.understandingwar.org/backgrounder
    
    # 目前返回模拟数据
    return DEFAULT_COUNTRIES.copy()


def get_news() -> list:
    """获取新闻 - 抓取 BBC 中文/新华网"""
    news = []
    
    # 尝试抓取 BBC 中文
    urls = [
        ("https://www.bbc.com/zhongwen/simp/topics/ck55y5l24qjt", "BBC中文"),
        ("https://www.reuters.com/world/middle-east/", "路透社"),
    ]
    
    for url, source in urls:
        content = fetch_url(url)
        if content:
            # 提取标题（简化版，实际需要更复杂的解析）
            # 这里可以用正则提取
            pass
    
    # 返回模拟新闻
    return [
        {
            "title": "以色列继续对加沙地带进行军事打击，造成重大人员伤亡",
            "source": "BBC中文",
            "url": "https://www.bbc.com/zhongwen/simp",
            "time": "2小时前"
        },
        {
            "title": "伊朗警告将对该地区最新袭击事件进行报复",
            "source": "路透社",
            "url": "https://www.reuters.com",
            "time": "3小时前"
        },
        {
            "title": "国际油价因中东局势紧张上涨超过2%",
            "source": "新华网",
            "url": "http://www.xinhuanet.com",
            "time": "4小时前"
        },
        {
            "title": "联合国呼吁各方保持克制，避免冲突升级",
            "source": "Al Jazeera",
            "url": "https://www.aljazeera.com",
            "time": "5小时前"
        },
        {
            "title": "美国增加在该地区的军事部署",
            "source": "BBC中文",
            "url": "https://www.bbc.com/zhongwen/simp",
            "time": "6小时前"
        }
    ]


def update_data():
    """更新所有数据"""
    print(f"[{datetime.now()}] 开始更新数据...")
    
    data = {
        "countries": get_conflict_data(),
        "oil": get_oil_prices(),
        "news": get_news(),
        "lastUpdate": datetime.now().isoformat()
    }
    
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 数据已更新: {DATA_FILE}")
    print(f"   更新时间: {data['lastUpdate']}")
    
    return data


if __name__ == "__main__":
    update_data()
