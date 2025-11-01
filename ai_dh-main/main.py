# 主程序 - 语音对话 + Live2D展示
import keyboard as kb
import time
from threading import Thread
from live2d import run_live2d, live2d_port, server_ip
from llm import chat_llm, mate_name, clear_history
from tts import text_to_speech
from asr import record_audio, recognize_audio, cleanup

# 全局状态
is_listening = True
is_speaking = False


def voice_chat():
    """语音对话循环"""
    global is_listening, is_speaking
    
    print("\n" + "=" * 60)
    print("🎤 语音对话已启动")
    print("=" * 60)
    print("💡 使用说明：")
    print("  - 直接说话即可，系统会自动识别")
    print("  - 按 Alt+X 暂停/恢复语音识别")
    print("  - 按 Alt+C 清空对话历史")
    print("  - 按 Ctrl+C 退出程序")
    print("=" * 60)
    print()
    
    # 测试麦克风
    try:
        print("🔍 正在测试麦克风...")
        test_audio = record_audio()
        print("✅ 麦克风测试成功\n")
    except Exception as e:
        print(f"\n❌ 麦克风测试失败: {e}")
        print("💡 请运行 'python 检测麦克风.py' 查看可用设备")
        print("💡 或使用文本输入版本: python main_text.py\n")
        return
    
    while True:
        try:
            if is_listening and not is_speaking:
                # 录音
                audio_data = record_audio()
                print("正在录音")
                
                # 识别
                text = recognize_audio(audio_data)
                
                if len(text) > 1:
                    print(f"\n👤 你: {text}")
                    
                    # 获取AI回复
                    is_speaking = True
                    print(f"🤖 {mate_name}正在思考...")
                    response = chat_llm(text)
                    print(f"🤖 {mate_name}: {response}\n")
                    
                    # 语音合成并播放
                    text_to_speech(response)
                    is_speaking = False
            else:
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"❌ 错误: {e}")
            is_speaking = False
            time.sleep(1)


def toggle_listening():
    """切换语音识别状态"""
    global is_listening
    is_listening = not is_listening
    status = "开启" if is_listening else "暂停"
    print(f"\n🔄 语音识别已{status}\n")


def clear_chat_history():
    """清空对话历史"""
    clear_history()
    print("\n🗑️  对话历史已清空\n")


if __name__ == "__main__":
    print("=" * 60)
    print("          AI虚拟伙伴 - 语音对话版")
    print("=" * 60)
    print(f"🌐 Live2D网址: http://127.0.0.1:{live2d_port}")
    print(f"🌐 局域网访问: http://{server_ip}:{live2d_port}")
    print("=" * 60)
    
    # 启动Live2D服务
    Thread(target=run_live2d, daemon=True).start()
    
    # 等待服务启动
    time.sleep(2)
    
    # 注册快捷键
    kb.add_hotkey('alt+x', toggle_listening)
    kb.add_hotkey('alt+c', clear_chat_history)
    
    try:
        # 启动语音对话
        voice_chat()
    except KeyboardInterrupt:
        print("\n\n👋 程序退出中...")
    finally:
        cleanup()
        print("✅ 已清理资源")
