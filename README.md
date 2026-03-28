# 🎵 Kimusic — AI Music Composition Toolkit

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 从概念到 MP3 — AI 驱动的音乐创作全流程工具包

Kimusic 是一个完整的音乐创作工具链，让你能够从故事概念出发，通过结构化的音乐蓝图，最终生成高质量的 MP3 音频文件。支持西方古典、中国传统、爵士、电影配乐等多种风格。

---

## ✨ 核心特性

- 🎼 **多风格支持** — 西方古典、中国传统、爵士、电影配乐、巴洛克、浪漫派、极简主义、嘻哈等
- 📝 **结构化创作流程** — 概念 → 蓝图 → 代码 → 渲染的五步工作流
- 🎹 **MIDI 音乐生成** — 使用 Python 和 midiutil 精确控制每个音符
- 🔊 **高质量音频输出** — 通过 FluidSynth 和 FFmpeg 渲染为 MP3
- 📚 **完整的音乐理论参考资料** — 包含乐理、乐器映射、流派模式
- ⚡ **自动环境配置** — 一键检查并安装所有依赖

---

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/kimusic.git
cd kimusic
```

### 2. 检查环境

```bash
bash scripts/check_env.sh
```

这个脚本会自动检查并安装以下依赖：
- [FluidSynth](https://www.fluidsynth.org/) — MIDI 合成器
- [FluidR3_GM](https://www.linkedin.com/pulse/fluidsynth-software-midi-synthesizer-rich-rothenberger) — GM 音色库
- [midiutil](https://midiutil.readthedocs.io/) — Python MIDI 库
- [FFmpeg](https://ffmpeg.org/) — 音频处理
- [LAME](https://lame.sourceforge.io/) — MP3 编码器

### 3. 开始创作

```bash
# 复制模板
cp scripts/compose_template.py my_composition.py

# 编辑你的作品
vim my_composition.py

# 运行生成
python3 my_composition.py
```

---

## 📖 创作工作流

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Step 1    │ → │   Step 2    │ → │   Step 3    │ → │   Step 4    │ → │   Step 5    │
│  Environment│    │   Concept   │    │  Blueprint  │    │    Code     │    │   Render    │
│   环境检查   │    │   概念设计   │    │   音乐蓝图   │    │   编写代码   │    │   渲染输出   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
      │                  │                  │                  │                  │
   运行脚本            确定故事            详细乐谱            Python           MP3
 check_env.sh         流派乐器           音符数据           代码实现            文件
```

### Step 1: 环境检查

```bash
bash scripts/check_env.sh
```

### Step 2: 概念设计 — 叙事种子

每个好作品都从一个**故事**开始，而不是音阶：

1. **标题** — 诗意或 evocative 的名字（如"月下听泉"、"草原黎明"）
2. **叙事弧线** — 听众的情感旅程（如"宁静黎明 → 能量升腾 → 胜利高潮 → 平静日落"）
3. **流派** — 参考 `references/genre-patterns.md`
4. **时长** — 目标时长（默认约 3 分钟）
5. **乐器配置** — 从 `references/gm-instruments.md` 选择 4-6 种乐器
6. **情绪调色板** — 3-5 个形容词（如"空灵、忧郁、明亮"）

### Step 3: 蓝图 — 音乐架构

**这是最关键的一步。** 蓝图是包含所有音乐决策的结构化文档，必须包含：

- **理论基础** — 音阶/调式、调号、和声语言
- **结构表** — 各段落的节拍、速度、时长
- **节拍偏移表** — 每个段落边界的累积节拍位置
- **速度映射** — 所有速度变化的 `(节拍, BPM)` 元组
- **乐器分配** — 轨道号、MIDI 通道、GM 音色、段落角色
- **和声进行** — 每小节的和弦标记
- **音符序列** — 每个轨道每个段落的完整 `(音高, 节拍, 时长)` 数据

📖 参考 `references/blueprint-guide.md` 获取完整模板和示例。

### Step 4: 代码 — 蓝图转 Python

使用提供的模板作为起点：

```python
# 常量：路径、节拍偏移、GM 音色、速度映射
# add() 辅助函数：(轨道, 音符, 偏移, 力度) → midi.addNote()
# 段落函数：intro(), section_a(), section_b(), ...
# create_midi() → 写入 .mid 文件
# render_audio() → fluidsynth + ffmpeg → .mp3
```

### Step 5: 渲染和交付

```bash
bash scripts/render.sh input.mid output.mp3
```

或直接让 Python 脚本处理（推荐）— `compose_template.py` 已包含渲染函数。

---

## 📁 项目结构

```
kimusic/
├── README.md                    # 本文件
├── SKILL.md                     # Kimi Code CLI Skill 定义
├── scripts/
│   ├── check_env.sh            # 环境检查和自动安装
│   ├── compose_template.py     # Python 作曲模板
│   └── render.sh               # MIDI → WAV → MP3 渲染脚本
└── references/
    ├── blueprint-guide.md      # 蓝图编写指南 + 示例
    ├── genre-patterns.md       # 流派特定模式（古典/爵士/中国/嘻哈等）
    ├── gm-instruments.md       # GM 乐器映射表
    └── music-theory.md         # 音乐理论参考（西方/中国）
```

---

## 🎨 支持的流派

| 流派 | 结构特点 | 推荐乐器 |
|------|---------|---------|
| **西方古典** | 三段式 ABA'、奏鸣曲式、回旋曲 | 长笛、双簧管、小提琴、中提琴、大提琴、低音提琴 |
| **中国传统** | 散-慢-中-快-散、五声音阶 | 尺八(箫)、古筝(琴)、二胡(小提琴替代)、扬琴(竖琴) |
| **爵士** | 12 小节蓝调、32 小节 AABA | 钢琴、贝斯、萨克斯、小号、颤音琴 |
| **电影配乐** | 主题陈述-发展-高潮-解决 | 弦乐合奏、圆号、定音鼓、合唱、钢琴 |
| **巴洛克** | 二段式、利都奈罗、赋格 | 羽管键琴、小提琴、大提琴、长笛 |
| **浪漫派** | 扩展三段式、自由形式 | 全管弦乐队配置 |
| **极简主义** | 重复+渐变、相位移动 | 钢琴、颤音琴、弦乐合奏 |
| **嘻哈** | 前奏-主歌-副歌-桥段 | 合成贝斯、电钢琴、垫子音色、鼓组 |

---

## 📚 参考资料

| 文件 | 何时阅读 | 内容 |
|------|---------|------|
| `references/music-theory.md` | 选择流派后 | 西方和声、中国五声音阶、调式、终止式 |
| `references/gm-instruments.md` | 选择乐器时 | 完整 GM 乐器表 + 中国/民族乐器映射 |
| `references/blueprint-guide.md` | 编写蓝图时 | 完整蓝图模板 + 注释示例 |
| `references/genre-patterns.md` | 选择流派时 | 流派特定模式：结构、和声、节奏、乐器配置 |

---

## 🎹 示例：中国风格《月下听泉》

```python
# 羽调式 (A C D E G)
PROGRAMS = [77, 107, 40, 46, 43, 14]  # 尺八、古筝、二胡、扬琴、低音、编钟

# 散-慢-中-快-散 结构
TEMPO_MAP = [(0, 52), (20, 64), (84, 92), (148, 126), (196, 56)]

# 音符示例 (尺八慢板)
melody = [
    (69, 0, 2), (72, 2, 1), (74, 3, 1),   # A4 C5 D5 — 温柔上升
    (76, 4, 2), (74, 6, 1), (72, 7, 1),   # E5 D5 C5 — 柔和下降
]
```

---

## ⚠️ 常见陷阱

1. **跳过蓝图** → 导致音乐不连贯。务必先编写蓝图。
2. **中国音乐中的非五声音阶音符** → 只使用 A C D E G (+ 偶尔的 F/B 装饰音)。
3. **节拍偏移计算错误** → 第 N 段偏移 = 所有前段节拍总和。仔细核对数学。
4. **B 段拍号变化** → 如切换到 3/4，每小节 = 3 拍，不是 4 拍。
5. **力度单调** → 在段落之间和乐句内部变化力度。没有力度的音乐是死的。
6. **FluidSynth 通道 9** → GM 中保留给打击乐。永远不要把旋律乐器分配到通道 9。
7. **时长超限** → 在写音符之前从速度映射计算总时长。调整小节数以达到目标。

---

## 🔧 系统要求

- Linux/macOS/WSL
- Python 3.7+
- 至少 500MB 磁盘空间（用于音色库）
- sudo 权限（用于安装系统依赖）

---

## 📄 许可证

[MIT](LICENSE) © Kimusic Authors

---

## 🙏 致谢

- [FluidSynth](https://www.fluidsynth.org/) — 优秀的开源 MIDI 合成器
- [FluidR3_GM](https://www.linkedin.com/pulse/fluidsynth-software-midi-synthesizer-rich-rothenberger) — 高质量的 GM 音色库
- [midiutil](https://midiutil.readthedocs.io/) — 简洁的 Python MIDI 库

---

<div align="center">

**用 Kimusic，让创意化为音符 🎵**

[开始使用](#快速开始) · [查看示例](#-示例中国风格月下听泉) · [报告问题](../../issues)

</div>
