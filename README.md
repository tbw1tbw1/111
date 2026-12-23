# 文本情感分析系统（基于情感词典 + 大语言模型）

《人工智能导论》课程设计项目。面向校园生活场景的文本情感分析网站，
采用「情感词典规则分析 + 大语言模型」的技术路线，判断文本的正面/负面/中性倾向。

## 功能特性

- 💬 输入文本（评论 / 影评 / 微博 / 心情），判断情感倾向（正面/负面/中性）
- 📊 输出情感得分与关键情感词
- 🧠 接入 DeepSeek 大模型生成更细致的分析（配置 API Key 后启用）
- 🧭 未配置 API Key 时自动回退到离线情感词典模式，开箱即用

## 运行环境

- Windows / macOS / Linux
- Python 3.8+
- 仅需安装 Flask；大模型调用使用标准库，无需 requests

## 安装与运行

### 方式一：零依赖运行（推荐）

- Windows：双击 `start.bat`
- 或命令行执行：

```bash
python server.py
```

启动后浏览器自动打开 <http://127.0.0.1:5000>。

### 方式二：Flask 版

```bash
pip install -r requirements.txt
python app.py
```

## 配置大模型（可选）

复制 `.env.example` 为 `.env` 并填写：

```
DEEPSEEK_API_KEY=sk-你的key
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

## 架构说明

```
用户输入文本
   │
   ▼
Flask / http.server 后端
   │
   ▼
情感分析编排 (assistant.py)
   ├── 词典法 (sentiment.py)：情感词匹配 + 否定/程度副词处理 → 情感倾向与得分
   ├── 已配置 API Key：提示词 (prompts.py) → DeepSeek 生成分析
   └── 未配置 API Key：离线回退，直接返回词典法结果
```

## 关键提示词记录（用于课程设计报告第 5 章）

1. **需求分析**：“请为文本情感分析系统列出功能清单，面向校园生活场景，按核心功能与扩展功能分类。”
2. **方案设计**：“用情感词典做一个中文情感分析网站，给出低成本、易部署的技术选型。”
3. **代码生成**：“用 Flask 实现情感分析接口，先用情感词典规则判断正负面，未配置 API Key 时直接返回词典法结果，逐步解释。”
4. **系统提示词**（见 `prompts.py`）：“你是一名情感分析助手……按‘情感倾向：…；情感强度：…；关键情感词：…’的格式回答。”

## 目录结构

```
sentiment-analysis/
├── lexicon.json         # 情感词典（正/负/程度/否定词）
├── sentiment.py         # 词典法情感分析
├── assistant.py         # 分析编排
├── llm_client.py        # DeepSeek 客户端
├── prompts.py           # 提示词模板
├── app.py               # Flask 入口
├── server.py            # 零依赖入口
├── templates/index.html
├── static/style.css
├── requirements.txt
├── .env.example
├── .gitignore
├── start.bat / start.sh
└── README.md
```
