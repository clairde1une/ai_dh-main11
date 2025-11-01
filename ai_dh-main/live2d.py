# Live2D展示模块
import json
import logging
import socket
from flask import Flask, send_from_directory, request, jsonify
from threading import Thread

# 加载配置
with open('data/db/config.json', 'r', encoding='utf-8') as file:
    config = json.load(file)
live2d_port = int(config["2D角色网页端口"])

# 获取本机IP
def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('223.5.5.5', 1))
        ip = s.getsockname()[0]
    except:
        ip = '127.0.0.1'
    return ip

server_ip = get_local_ip()

# Flask应用
app = Flask(__name__, static_folder='dist')
logging.getLogger('werkzeug').setLevel(logging.ERROR)


@app.route('/')
def index():
    return app.send_static_file('live2d_web.html')


@app.route('/assets/<path:path>')
def serve_static(path):
    return send_from_directory('./dist/assets', path)


@app.route('/api/get_mouth_y')
def read_txt():
    try:
        with open("data/cache/cache.txt", "r") as f:
            return json.dumps({"y": f.read()})
    except:
        return json.dumps({"y": "0"})


@app.route('/api/chat', methods=['POST'])
def chat():
    """处理聊天请求"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': '消息不能为空'}), 400
        
        # 导入LLM和TTS模块
        from llm import chat_llm
        from tts import text_to_speech
        
        # 获取AI回复
        response = chat_llm(user_message)
        
        # 在后台播放语音
        Thread(target=text_to_speech, args=(response,), daemon=True).start()
        
        return jsonify({'response': response})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def run_live2d():
    app.run(port=live2d_port, host="0.0.0.0", debug=False)
