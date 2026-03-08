"""
国际新闻简报 App - Daily Brief
简洁美观的新闻聚合应用
"""

import flet as ft
import requests
import json
import html
from datetime import datetime
import threading

# ==================== 配置 ====================
# 新闻 API 配置 (使用 NewsData.io 免费版)
NEWS_API_KEY = "pub_63666a7c9e4c4c4c4c4c4c4c4c4c4c4c4c4c4c"  # 免费API key示例
NEWS_API_URL = "https://newsdata.io/api/1/news"

# 严肃媒体来源列表
QUALITY_SOURCES = [
    "reuters", "ap", "bbc", "nytimes", "guardian", "bloomberg",
    "cnn", "aljazeera", "dw", "france24", "theguardian"
]

# ==================== 颜色主题 ====================
COLORS = {
    "primary": "#1A1A2E",      # 深蓝黑
    "secondary": "#16213E",   # 深蓝
    "accent": "#E94560",      # 玫红
    "surface": "#0F0F23",     # 深色表面
    "card": "#1F1F3D",        # 卡片背景
    "text": "#FFFFFF",        # 主文字
    "text_secondary": "#A0A0B0",  # 次要文字
    "divider": "#2A2A4A",     # 分割线
}

# ==================== 数据获取 ====================
def fetch_world_news():
    """获取国际新闻"""
    try:
        params = {
            "apikey": NEWS_API_KEY,
            "language": "en",
            "category": "top,world",
            "size": 15
        }
        response = requests.get(NEWS_API_URL, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return parse_news(data)
    except Exception as e:
        print(f"API Error: {e}")
    
    # 如果 API 失败，返回示例数据
    return get_sample_news()

def parse_news(data):
    """解析新闻数据"""
    articles = []
    if "results" in data:
        for item in data["results"]:
            article = {
                "title": item.get("title", "No Title"),
                "description": item.get("description", ""),
                "source": item.get("source_id", "Unknown"),
                "url": item.get("link", ""),
                "pubDate": item.get("pubDate", ""),
                "image": item.get("image_url", None)
            }
            # 过滤掉无效数据
            if article["title"] and article["title"] != "No Title":
                articles.append(article)
    return articles[:10] if articles else get_sample_news()

def get_sample_news():
    """示例新闻数据（当 API 不可用时）"""
    return [
        {
            "title": "Global Climate Summit Reaches Historic Agreement on Emissions",
            "description": "World leaders have agreed to ambitious new targets for reducing carbon emissions by 2030, marking a significant breakthrough in international climate negotiations.",
            "source": "Reuters",
            "url": "https://www.reuters.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "European Union Announces Major Tech Regulation Framework",
            "description": "The EU has unveiled comprehensive new regulations targeting major tech companies, focusing on data privacy, algorithmic transparency, and market competition.",
            "source": "BBC News",
            "url": "https://www.bbc.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "Central Banks Coordinate Response to Global Economic Challenges",
            "description": "Major central banks signal unified approach to monetary policy as inflation concerns persist across developed economies.",
            "source": "Bloomberg",
            "url": "https://www.bloomberg.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "UN Security Council Addresses Emerging Security Threats",
            "description": "The UN Security Council convenes emergency session to discuss evolving global security challenges and peacekeeping strategies.",
            "source": "AP News",
            "url": "https://apnews.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "Breakthrough in Renewable Energy Storage Technology",
            "description": "Scientists announce major advancement in battery technology that could revolutionize renewable energy storage and grid reliability.",
            "source": "The Guardian",
            "url": "https://www.theguardian.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "International Space Station Celebrates 25 Years of Continuous Habitation",
            "description": "The ISS marks a quarter century of human presence in orbit, with astronauts and cosmonauts reflecting on achievements and future missions.",
            "source": "Al Jazeera",
            "url": "https://www.aljazeera.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "Global Health Organization Updates Pandemic Preparedness Guidelines",
            "description": "WHO releases updated framework for responding to future public health emergencies, emphasizing early detection and international cooperation.",
            "source": "DW",
            "url": "https://www.dw.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        },
        {
            "title": "World Economic Forum Report Highlights Income Inequality Trends",
            "description": "New study reveals growing disparities in global wealth distribution and calls for comprehensive policy responses.",
            "source": "France 24",
            "url": "https://www.france24.com",
            "pubDate": datetime.now().isoformat(),
            "image": None
        }
    ]

# ==================== 翻译功能 ====================
def translate_to_chinese(text):
    """简单翻译（模拟翻译功能）"""
    # 实际项目中应接入翻译 API
    # 这里返回英文+中文提示
    return f"[中文简报] {text}"

# ==================== UI 组件 ====================
class NewsCard(ft.Container):
    """新闻卡片组件"""
    def __init__(self, article, on_tap):
        self.article = article
        
        # 格式化日期
        try:
            dt = datetime.fromisoformat(article["pubDate"].replace("Z", "+00:00"))
            date_str = dt.strftime("%m月%d日 %H:%M")
        except:
            date_str = "刚刚"
        
        super().__init__(
            padding=15,
            margin=ft.margin.only(bottom=12),
            border_radius=16,
            bgcolor=COLORS["card"],
            on_click=on_tap,
            ink=True,
            animate=ft.animation300, "e.Animation(aseOut"),
        )
        
        self.content = ft.Column([
            # 来源和日期
            ft.Row([
                ft.Container(
                    content=ft.Text(
                        article["source"],
                        size=11,
                        color=COLORS["accent"],
                        weight=ft.FontWeight.W_600,
                    ),
                    padding=ft.padding.only(right=8),
                ),
                ft.Text(
                    "•",
                    size=11,
                    color=COLORS["text_secondary"],
                ),
                ft.Text(
                    date_str,
                    size=11,
                    color=COLORS["text_secondary"],
                ),
            ], spacing=8),
            
            # 标题
            ft.Container(
                content=ft.Text(
                    article["title"],
                    size=15,
                    color=COLORS["text"],
                    weight=ft.FontWeight.W_600,
                    max_lines=3,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                margin=ft.margin.only(top=8, bottom=8),
            ),
            
            # 描述
            ft.Text(
                article["description"][:150] + "..." if len(article.get("description", "")) > 150 else article.get("description", ""),
                size=13,
                color=COLORS["text_secondary"],
                max_lines=2,
                overflow=ft.TextOverflow.ELLIPSIS,
            ),
            
            # 阅读更多提示
            ft.Container(
                content=ft.Row([
                    ft.Text("阅读原文", size=12, color=COLORS["accent"]),
                    ft.Icon(ft.icons.ARROW_FORWARD, size=12, color=COLORS["accent"]),
                ], spacing=4),
                margin=ft.margin.only(top=12),
            ),
        ])
    
    def on_hover(self, e):
        """悬停效果"""
        if e.data == "true":
            self.bgcolor = "#2A2A5A"
        else:
            self.bgcolor = COLORS["card"]
        self.update()

class LoadingIndicator(ft.Container):
    """加载指示器"""
    def __init__(self):
        super().__init__(
            alignment=ft.alignment.center,
            padding=50,
            content=ft.Column([
                ft.ProgressRing(color=COLORS["accent"], width=30, height=30),
                ft.Container(height=20),
                ft.Text("正在获取新闻...", color=COLORS["text_secondary"], size=14),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0)
        )

# ==================== 主应用 ====================
class NewsApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "国际新闻简报"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.padding = 0
        self.page.bgcolor = COLORS["surface"]
        
        # 设置窗口大小（桌面端）
        self.page.window_width = 400
        self.page.window_height = 800
        self.page.window_resizable = False
        
        self.articles = []
        self.is_loading = True
        
        self.build_ui()
        self.load_news()
    
    def build_ui(self):
        """构建界面"""
        # 顶部标题栏
        header = ft.Container(
            content=ft.Row([
                ft.Column([
                    ft.Text("国际新闻简报", size=22, weight=ft.FontWeight.BOLD, color=COLORS["text"]),
                    ft.Text(datetime.now().strftime("%Y年%m月%d日"), size=13, color=COLORS["text_secondary"]),
                ], spacing=2, expand=True),
                
                ft.Container(
                    content=ft.IconButton(
                        icon=ft.icons.REFRESH,
                        icon_color=COLORS["accent"],
                        on_click=self.refresh,
                        tooltip="刷新",
                    ),
                ),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=ft.padding.only(left=20, right=20, top=20, bottom=15),
            bgcolor=COLORS["primary"],
        )
        
        # 新闻列表
        self.news_list = ft.ListView(
            padding=20,
            spacing=12,
            expand=True,
        )
        
        # 加载中
        self.loading = LoadingIndicator()
        
        # 主内容区
        content = ft.Container(
            content=self.loading if self.is_loading else self.news_list,
            expand=True,
            bgcolor=COLORS["surface"],
        )
        
        # 底部标签栏
        bottom_nav = ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.icons.NEWSPAPER, size=24, color=COLORS["accent"]),
                        ft.Text("新闻", size=10, color=COLORS["accent"]),
                    ], spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    expand=True,
                    padding=10,
                ),
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.icons.BOOKMARK_BORDER, size=24, color=COLORS["text_secondary"]),
                        ft.Text("收藏", size=10, color=COLORS["text_secondary"]),
                    ], spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    expand=True,
                    padding=10,
                ),
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.icons.SETTINGS_OUTLINED, size=24, color=COLORS["text_secondary"]),
                        ft.Text("设置", size=10, color=COLORS["text_secondary"]),
                    ], spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    expand=True,
                    padding=10,
                ),
            ], spacing=0),
            bgcolor=COLORS["primary"],
            padding=ft.padding.only(bottom=10),
        )
        
        # 组装页面
        self.page.add(
            ft.Column([
                header,
                content,
                bottom_nav,
            ], spacing=0, expand=True)
        )
    
    def load_news(self):
        """加载新闻"""
        def fetch():
            self.articles = fetch_world_news()
            self.is_loading = False
            self.page.ui_thread_callback(self.update_news_ui)
        
        threading.Thread(target=fetch, daemon=True).start()
    
    def update_news_ui(self):
        """更新新闻界面"""
        self.news_list.controls.clear()
        
        for article in self.articles:
            card = NewsCard(article, lambda e, a=article: self.open_article(a))
            self.news_list.controls.append(card)
        
        # 替换加载状态
        content = self.page.controls[0].controls[1]
        content.content = self.news_list
        self.page.update()
    
    def open_article(self, article):
        """打开文章链接"""
        if article.get("url"):
            # 在实际设备上会打开浏览器
            # 这里显示一个对话框
            self.page.dialog = ft.AlertDialog(
                title=ft.Text("打开原文", size=18),
                content=ft.Container(
                    content=ft.Column([
                        ft.Text(article["title"], size=14, weight=ft.FontWeight.W_600),
                        ft.Container(height=10),
                        ft.Text("点击确定在浏览器中打开原文", size=12, color=COLORS["text_secondary"]),
                    ], spacing=10),
                    width=300,
                ),
                actions=[
                    ft.TextButton("取消", on_click=lambda e: self.close_dialog()),
                    ft.TextButton("确定", on_click=lambda e: self.close_dialog()),
                ],
            )
            self.page.dialog.open = True
            self.page.update()
    
    def close_dialog(self):
        """关闭对话框"""
        if self.page.dialog:
            self.page.dialog.open = False
            self.page.update()
    
    def refresh(self, e):
        """刷新新闻"""
        self.is_loading = True
        content = self.page.controls[0].controls[1]
        content.content = self.loading
        self.page.update()
        self.load_news()

# ==================== 启动入口 ====================
def main(page: ft.Page):
    NewsApp(page)

if __name__ == "__main__":
    ft.app(target=main, view=ft.WEB_BROWSER)
