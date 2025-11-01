# 语音识别模块
import json
import wave
import pyaudio
import numpy as np
from funasr_onnx import SenseVoiceSmall

# 加载配置
with open('data/db/config.json', 'r', encoding='utf-8') as file:
    config = json.load(file)

asr_sensitivity = config.get("语音识别灵敏度", "高")

# 加载麦克风配置
try:
    with open('data/set/more_set.json', 'r', encoding='utf-8') as file15:
        more_set = json.load(file15)
    mic_num = int(more_set.get("麦克风编号", 15))  # 默认使用设备10（Realtek麦克风）
except:
    mic_num = 10  # 使用Realtek麦克风

# 设置静音时长
if asr_sensitivity == "高":
    SILENCE_DURATION = 2
elif asr_sensitivity == "中":
    SILENCE_DURATION = 3
else:
    SILENCE_DURATION = 4

# 音频参数
FORMAT = pyaudio.paInt16
CHANNELS, RATE, CHUNK = 2, 16000, 1024  # 改为2通道以支持立体声麦克风
SILENCE_CHUNKS = SILENCE_DURATION * RATE / CHUNK

# 初始化
p = pyaudio.PyAudio()
stream = None
model = None
cache_path = "data/cache/cache_record.wav"


def rms(data):
    """计算RMS值"""
    return np.sqrt(np.mean(np.frombuffer(data, dtype=np.int16) ** 2))


def dbfs(rms_value):
    """计算dBFS值"""
    if rms_value == 0:
        return -100
    return 20 * np.log10(rms_value / (2 ** 15))


def record_audio():
    """录音"""
    global stream
    
    frames = []
    recording = True
    silence_counter = 0
    
    if stream is None:
        try:
            if mic_num is not None:
                stream = p.open(
                    format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK,
                    input_device_index=mic_num
                )
            else:
                stream = p.open(
                    format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK
                )
        except Exception as e:
            print(f"❌ 麦克风初始化失败: {e}")
            print("💡 请运行 'python 检测麦克风.py' 查看可用设备")
            raise
    
    while recording:
        data = stream.read(CHUNK)
        frames.append(data)
        
        current_rms = rms(data)
        current_dbfs = dbfs(current_rms)
        
        # 检查是否为nan
        if str(current_dbfs) != "nan":
            silence_counter += 1
            if silence_counter > SILENCE_CHUNKS:
                recording = False
        else:
            silence_counter = 0
    
    return b''.join(frames)


def recognize_audio(audiodata):
    """识别语音"""
    global model
    
    if model is None:
        model = SenseVoiceSmall("data/model/sensevoice-small-onnx-quant", batch_size=10, quantize=True)
    
    # 如果是立体声，转换为单声道
    if CHANNELS == 2:
        # 将立体声转为单声道（取平均值）
        audio_array = np.frombuffer(audiodata, dtype=np.int16)
        audio_array = audio_array.reshape(-1, 2)
        audio_mono = audio_array.mean(axis=1).astype(np.int16)
        audiodata = audio_mono.tobytes()
        save_channels = 1
    else:
        save_channels = CHANNELS
    
    # 保存音频数据（单声道）
    with wave.open(cache_path, 'wb') as wf:
        wf.setnchannels(save_channels)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(audiodata)
    
    try:
        # 识别
        res = model(cache_path, language="auto", use_itn=False)
        info = res[0].split('<|')[1:]
        
        # 提取情感和事件
        emotion = info[1].split('|>')[0] if len(info) > 1 else ""
        event = info[2].split('|>')[0] if len(info) > 2 else ""
        text = info[3].split('}')[0].split('|>')[1] if len(info) > 3 else ""
        
        # 情感和事件映射
        emotion_dict = {
            "HAPPY": "[开心]", "SAD": "[伤心]", "ANGRY": "[愤怒]", 
            "DISGUSTED": "[厌恶]", "SURPRISED": "[惊讶]", 
            "NEUTRAL": "", "EMO_UNKNOWN": ""
        }
        event_dict = {
            "BGM": "[背景音乐]", "Applause": "[鼓掌]", "Laughter": "[大笑]",
            "Cry": "[哭]", "Sneeze": "[打喷嚏]", "Cough": "[咳嗽]",
            "Breath": "[深呼吸]", "Speech": "", "Event_UNK": ""
        }
        
        emotion = emotion_dict.get(emotion, emotion)
        event = event_dict.get(event, event)
        result = event + text + emotion
        
        print(f"📝 识别结果: {result}")
        return result
    except Exception as e:
        print(f"❌ 识别失败: {e}")
        return ""


def cleanup():
    """清理资源"""
    global stream, p
    if stream:
        stream.stop_stream()
        stream.close()
    p.terminate()
