# 语音合成模块
import asyncio
import edge_tts
import pygame as pg
from threading import Thread
import time
import numpy as np
import librosa

# 配置
voice_path = 'data/cache/cache_voice.mp3'
edge_speaker = "zh-CN-XiaoyiNeural"  # 晓艺-年轻女声


def play_voice():
    """播放语音"""
    def play_mp3_th():
        pg.init()
        try:
            pg.mixer.music.load(voice_path)
            pg.mixer.music.play()
            while pg.mixer.music.get_busy():
                pg.time.Clock().tick(1)
            pg.mixer.music.stop()
        except:
            pass
        pg.quit()
    
    Thread(target=play_mp3_th).start()


def play_live2d():
    """读取缓存音频播放Live2D对口型动作"""
    try:
        # 加载音频文件
        x, sr = librosa.load(voice_path, sr=8000)
        print()
        
        # 归一化处理
        x = x - min(x)
        if max(x) > 0:
            x = x / max(x)
        
        # 对数变换增强对比度
        x = np.log(x + 1e-10) + 1
        if max(x) > 0:
            x = x / max(x) * 1.2
        
        # 限制范围在0-1之间
        x = np.clip(x, 0, 1)
        
        # 开始时间
        s_time = time.time()
        
        # 按照音频时长循环更新口型
        audio_length = len(x) / 8000  # 音频总时长（秒）
        
        while True:
            elapsed = time.time() - s_time
            if elapsed >= audio_length:
                break
            
            # 计算当前应该读取的音频位置
            index = int(elapsed * 8000)
            if index < len(x):
                it = float(x[index])
            else:
                it = 0
            
            # 写入口型数据
            with open("data/cache/cache.txt", "w") as cache_file:
                cache_file.write(str(it))
            
            time.sleep(0.05)  # 每100ms更新一次
            
    except Exception as e:
        print(f"口型同步错误: {e}")
    
    # 播放结束，闭嘴
    time.sleep(0.1)
    with open("data/cache/cache.txt", "w") as cache_file:
        cache_file.write("0")


async def generate_tts(text):
    """生成语音"""
    communicate = edge_tts.Communicate(text, edge_speaker)
    await communicate.save(voice_path)


def text_to_speech(text):
    """文字转语音并播放"""
    try:
        # 过滤思维链
        # if "</think>" in text:
        #     text = text.split("</think>")[-1].strip()
        
        # 初始化口型为闭合
        with open("data/cache/cache.txt", "w") as f:
            f.write("0")
        
        # 生成语音
        asyncio.run(generate_tts(text))
        
        # 播放语音
        play_voice()
        
        # 启动口型同步
        Thread(target=play_live2d, daemon=True).start()
        
        return True
    except Exception as e:
        print(f"语音合成失败: {e}")
        # 确保出错时也闭嘴
        with open("data/cache/cache.txt", "w") as f:
            f.write("0")
        return False
