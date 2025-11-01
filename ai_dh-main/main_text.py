# 文本输入版本 - 不需要麦克风
import time
from threading import Thread
from live2d import run_live2d, live2d_port, server_ip
from llm import chat_llm, mate_name, clear_history
from tts import text_to_speech
import webbrowser

print("=" * 60)
print("          AI虚拟伙伴 - 文本对话版")
print("=" * 60)
print(f"🌐 Live2D网址: http://127.0.0.1:{live2d_port}")
print(f"🌐 局域网访问: http://{server_ip}:{live2d_port}")
print("=" * 60)

# 启动Live2D服务
Thread(target=run_live2d, daemon=True).start()
time.sleep(2)

print("\n" + "=" * 60)
print("💬 文本对话已启动")
print("=" * 60)
print("💡 使用说明：")
print("  - 直接输入文字后按Enter发送")
print("  - 输入 'clear' 清空对话历史")
print("  - 输入 'open' 打开Live2D网页")
print("  - 输入 'quit' 或 'exit' 退出程序")
print("=" * 60)
print()

# 自动打开浏览器
try:
    webbrowser.open(f"http://127.0.0.1:{live2d_port}")
    print("✅ 已自动打开Live2D网页\n")
except:
    print("💡 请手动打开浏览器访问 Live2D 网页\n")

try:
    while True:
        # 获取用户输入
        user_input = input(f"你: ").strip()
        
        if not user_input:
            continue
            
        # 处理命令
        if user_input.lower() in ['quit', 'exit', '退出']:
            print("\n👋 再见！")
            break
        elif user_input.lower() in ['clear', '清空']:
            clear_history()
            print("🗑️  对话历史已清空\n")
            continue
        elif user_input.lower() in ['open', '打开']:
            webbrowser.open(f"http://127.0.0.1:{live2d_port}")
            print("✅ 已打开Live2D网页\n")
            continue
        
        # 获取AI回复
        print(f"🤖 {mate_name}正在思考...")
        response = chat_llm(user_input)
        print(f"🤖 {mate_name}: {response}")
        
        # 语音播放
        print("🔊 正在播放语音...\n")
        text_to_speech(response)
        
except KeyboardInterrupt:
    print("\n\n👋 程序退出")
except Exception as e:
    print(f"\n❌ 错误: {e}")
