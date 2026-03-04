#!/usr/bin/env python3
"""
viki_babe Mission Control - 后端服务
提供实时数据API
"""
import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from datetime import datetime

# Zeabur 提供 PORT 环境变量
PORT = int(os.environ.get("PORT", 18900))

# 使用相对于脚本的路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")
HTML_FILE = os.path.join(BASE_DIR, "index.html")

# 初始化数据文件
def init_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump({
                "tasks": [
                    {"name": "这周赚5000", "priority": "high", "status": "pending", "progress": 0},
                    {"name": "配置企业微信Demo", "priority": "high", "status": "pending", "progress": 0},
                    {"name": "录制投资人视频", "priority": "medium", "status": "pending", "progress": 0},
                    {"name": "物色技术合伙人", "priority": "medium", "status": "in-progress", "progress": 30},
                    {"name": "准备简历面试", "priority": "low", "status": "in-progress", "progress": 20},
                ],
                "history": [],
                "system": {
                    "gateway": "运行中 (PID 5864)",
                    "whatsapp": "已连接",
                    "model": "MiniMax-M2.5",
                    "start_time": "2026-03-04 12:23"
                }
            }, f, ensure_ascii=False, indent=2)

# 获取系统状态
def get_system_status():
    return {
        "gateway": "运行中",
        "whatsapp": "已连接",
        "model": "MiniMax-M2.5",
        "deployed": True,
        "deploy_time": datetime.now().isoformat()
    }

# API处理器
class APIHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/data':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 读取当前数据
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, 'r') as f:
                    data = json.load(f)
            else:
                data = {}
            
            # 添加实时状态
            data['timestamp'] = datetime.now().isoformat()
            data['system'] = get_system_status()
            
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode())
            
        elif self.path == '/api/update':
            # 更新任务/历史数据
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {"status": "ok", "message": "API就绪"}
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == '/' or self.path == '/index.html':
            self.path = '/index.html'
            return SimpleHTTPRequestHandler.do_GET(self)
        else:
            # 其他静态文件
            self.path = self.path.lstrip('/')
            return SimpleHTTPRequestHandler.do_GET(self)
    
    def log_message(self, format, *args):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {format % args}")

def start_server():
    init_data()
    server = HTTPServer(('0.0.0.0', PORT), APIHandler)
    print(f"🚀 viki_babe Mission Control 启动!")
    print(f"📍 访问地址: http://localhost:{PORT}")
    server.serve_forever()

if __name__ == '__main__':
    start_server()
