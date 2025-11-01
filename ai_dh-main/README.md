# AI虚拟伙伴 - 语音对话版

这是一个精简版本，保留了**语音对话**和**Live2D展示**功能，删除了网页聊天界面。

## ✨ 功能特性

- 🎤 **实时语音识别** - 说话即可，自动识别
- 🤖 **AI对话** - DeepSeek-R1-7B大语言模型
- 🔊 **语音合成** - edge-tts云端语音合成
- 💃 **Live2D展示** - 2D数字人实时展示

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

**注意：** 需要下载SenseVoice语音识别模型：
- 下载地址：https://modelscope.cn/models/iic/SenseVoiceSmall-onnx
- 解压后放入 `data/model` 文件夹

### 2. 配置API密钥

编辑 `data/set/key_set.txt`，填入你的SiliconCloud API密钥：

```
[SiliconCloud硅基流动平台key(免费获取网址:siliconflow.cn)]
sk-你的密钥

[BigModel智谱开放平台key(免费获取网址:bigmodel.cn)]
xxxxx.xxxxx

[Spark讯飞开放平台key(免费获取网址:xinghuo.xfyun.cn)]
xxxxx:xxxxx

[腾讯云混元大模型平台key(免费获取网址:console.cloud.tencent.com/hunyuan)]
sk-xxxxxxxxxx
```

### 3. 启动程序

**方法一：使用批处理文件**
```
双击运行 "启动语音对话.bat"
```

**方法二：使用命令行**
```bash
python main.py
```

### 4. 使用说明

程序启动后：
1. 浏览器会自动打开Live2D展示页面
2. 直接对着麦克风说话即可
3. AI会自动识别、回复并播放语音

## ⌨️ 快捷键

- **Alt+X** - 暂停/恢复语音识别
- **Alt+C** - 清空对话历史
- **Ctrl+C** - 退出程序

## 📁 项目结构

```
.
├── main.py              # 主程序
├── live2d.py            # Live2D服务
├── asr.py               # 语音识别
├── tts.py               # 语音合成
├── llm.py               # 大语言模型
├── data/
│   ├── db/
│   │   ├── config.json  # 配置文件
│   │   └── memory.db    # 对话历史
│   ├── model/           # 语音识别模型
│   ├── set/
│   │   └── key_set.txt  # API密钥
│   └── cache/           # 临时文件
└── dist/
    ├── live2d_web.html  # Live2D网页
    └── assets/
        └── live2d_model/  # Live2D模型

```

## ⚙️ 配置说明

编辑 `data/db/config.json` 可以修改：

```json
{
    "虚拟伙伴名称": "小月",
    "虚拟伙伴人设": "你的人设描述...",
    "用户名": "开拓者",
    "语音识别灵敏度": "高",
    "2D角色网页端口": "5261"
}
```

**语音识别灵敏度：**
- `高` - 2秒静音后停止录音
- `中` - 3秒静音后停止录音
- `低` - 4秒静音后停止录音

## 🎭 更换Live2D模型

运行配置工具：
```bash
python 配置Live2D.py
```

或查看详细教程：`更换Live2D模型.md`

## ❓ 常见问题

### Q: 语音识别不工作？
A: 
1. 确认已下载SenseVoice模型到 `data/model` 文件夹
2. 检查麦克风权限
3. 调整语音识别灵敏度

### Q: AI不回复？
A: 
1. 检查API密钥是否正确
2. 确认网络连接正常
3. 查看控制台错误信息

### Q: 没有声音？
A: 
1. 检查系统音量
2. 确认扬声器/耳机连接正常
3. 检查pygame是否正确安装

## 📝 许可证

GPL-3.0

## 🙏 致谢

- SenseVoice - 语音识别
- edge-tts - 语音合成
- DeepSeek - 大语言模型
- Live2D - 2D角色展示
