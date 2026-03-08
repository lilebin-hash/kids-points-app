#!/usr/bin/env python3
"""
中东局势监控 - HTTP 服务器
提供网页展示和数据API
"""

import http.server
import json
import socketserver
import threading
from pathlib import Path
from datetime import datetime

# 配置
PORT = 8888
PROJECT_ROOT = Path(__file__).parent.parent
STATIC_DIR = PROJECT_ROOT / 'static'
DATA_FILE = PROJECT_ROOT / 'data' / 'data.json'

# 初始数据（如果没有数据文件时使用）
DEFAULT_DATA = {
    "countries": {
        "Israel": {"missileAttacks": 1523, "casualties": 8432},
        "Lebanon": {"missileAttacks": 892, "casualties": 2341},
        "Syria": {"missileAttacks": 456, "casualties": 1234},
        "Iraq": {"missileAttacks": 234, "casualties": 567},
        "Iran": {"missileAttacks": 89, "casualties": 234},
        "Yemen": {"missileAttacks": 167, "casualties": 456},
        "Palestine": {"missileAttacks": 2345, "casualties": 12345},
        "Jordan": {"missileAttacks": 12, "casualties": 34},
        "Turkey": {"missileAttacks": 5, "casualties": 15}
    },
    "oil": {
        "wti": {"price": "$78.42", "change": 2.34},
        "brent": {"price": "$82.15", "change": 1.87}
    },
    "news": [
        {"title": "以色列继续对加沙地带进行军事打击", "source": "BBC中文", "url": "https://www.bbc.com/zhongwen/simp", "time": "2小时前"},
        {"title": "伊朗警告将对该地区最新袭击进行报复", "source": "路透社", "url": "https://www.reuters.com", "time": "3小时前"},
        {"title": "国际油价因中东局势紧张上涨", "source": "新华社", "url": "http://www.xinhuanet.com", "time": "4小时前"},
        {"title": "联合国呼吁各方保持克制", "source": "Al Jazeera", "url": "https://www.aljazeera.com", "time": "5小时前"},
        {"title": "美国增加在该地区的军事部署", "source": "BBC中文", "url": "https://www.bbc.com/zhongwen/simp", "time": "6小时前"}
    ],
    "lastUpdate": datetime.now().isoformat()
}


class MiddleEastHandler(http.server.SimpleHTTPRequestHandler):
    """自定义 HTTP 处理器"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)
    
    def do_GET(self):
        """处理 GET 请求"""
        if self.path == '/api/data':
            self.send_json_response()
        else:
            super().do_GET()
    
    def send_json_response(self):
        """发送 JSON 响应"""
        # 尝试读取数据文件
        data = self.get_data()
        
        response = json.dumps(data, ensure_ascii=False)
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache')
        self.end_headers()
        self.wfile.write(response.encode('utf-8'))
    
    def get_data(self):
        """获取数据"""
        if DATA_FILE.exists():
            try:
                with open(DATA_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"读取数据失败: {e}")
        
        return DEFAULT_DATA
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {args[0]}")


def run_server():
    """运行服务器"""
    # 监听所有网络接口
    class ReusableTCPServer(socketserver.TCPServer):
        allow_reuse_address = True
    
    with ReusableTCPServer(("", PORT), MiddleEastHandler) as httpd:
        print(f"""
🌍 中东局势监控服务器已启动
================================
📍 访问地址: http://localhost:{PORT}
📰 API端点: http://localhost:{PORT}/api/data
================================
按 Ctrl+C 停止服务器
        """)
        httpd.serve_forever()


def start_background_update():
    """启动后台数据更新"""
    import time
    import subprocess
    
    # 先更新一次数据
    scraper = PROJECT_ROOT / 'scripts' / 'scraper.py'
    if scraper.exists():
        try:
            subprocess.run(['python3', str(scraper)], check=True)
        except Exception as e:
            print(f"初始数据更新失败: {e}")
    
    # 每小时更新一次
    while True:
        time.sleep(3600)  # 1小时
        try:
            if scraper.exists():
                subprocess.run(['python3', str(scraper)], check=True)
                print(f"[{datetime.now()}] 数据已更新")
        except Exception as e:
            print(f"数据更新失败: {e}")


if __name__ == "__main__":
    # 启动后台数据更新线程
    update_thread = threading.Thread(target=start_background_update, daemon=True)
    update_thread.start()
    
    # 启动服务器
    run_server()
