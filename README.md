<!--
============================================================
ThinkCheck Lite - AI矛盾检测工具
作者：李广好 (luoxuejian000)
项目地址：https://github.com/luoxuejian000/thinkcheck-lite
许可证：MIT License (允许商用、修改、分发，但需保留此版权声明)
理论体系：晶脉哲学与谐振理论
版本：1.0.0 (2026-05)
联系邮箱：448798112@qq.com
============================================================
-->

# ThinkCheck Lite

> 🧠 一键检测AI回答中的逻辑矛盾 | 基于晶脉哲学谐振理论

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)](https://github.com/luoxuejian000/thinkcheck-lite/releases)
[![GitHub stars](https://img.shields.io/github/stars/luoxuejian000/thinkcheck-lite?style=social)](https://github.com/luoxuejian000/thinkcheck-lite)

## 📹 效果演示

[🎬 点击观看 ThinkCheck Lite 完整演示视频](https://github.com/luoxuejian000/thinkcheck-lite/releases/download/v1.0.0/thinkcheck-lite.mp4)

## ✨ 产品定位

ThinkCheck Lite 是从完整谐振评估系统（ThinkCheck Harmony 3.0）中抽取出的"矛盾检测"轻量工具。它专注于AI推理过程的**(A维度)**，用最简单的交互呈现AI内容中最常见的逻辑硬伤。

**为什么需要它？**
- AI生成的文本看似流畅，但经常出现前后数字不一致、立场反转、时间错乱等问题
- 传统拼写检查无法发现这些**语义层面的逻辑矛盾**
- ThinkCheck Lite 用规则引擎**秒级定位**这些隐蔽的逻辑漏洞

## 🚀 核心功能

| 检测类型 | 说明 | 示例 |
| :--- | :--- | :--- |
| **反义词矛盾** | 检测正反义词对的同时出现 | "支持这个决定" vs "不支持这个决定" |
| **数字冲突** | 同一实体的数值前后不一致 | "价格是100元" vs "定价200元" |
| **时间顺序矛盾** | 时序词的逻辑错误 | "首先…最后…" 的错位 |

## 📦 快速开始

### 方式一：Chrome 浏览器扩展
1. 打开 Chrome 浏览器，访问 `chrome://extensions/`
2. 开启右上角的 **"开发者模式"**
3. 点击 **"加载已解压的扩展程序"**，选择本项目中的 `extension/` 文件夹
4. 在任何网页选中文本，右键选择 **"用 ThinkCheck 检查矛盾"** 即可

### 方式二：网页版
1. 部署后端 API（见下方部署指南）
2. 打开 `web/index.html`（可直接托管到 Vercel 等平台）
3. 在文本框中粘贴 AI 生成的文本，点击"检查矛盾"

### 方式三：本地运行 Demo
```bash
# 克隆仓库
git clone https://github.com/luoxuejian000/thinkcheck-lite.git
cd thinkcheck-lite

# 运行演示脚本
python demo.py
```

### 方式四：API 调用
```bash
curl -X POST https://YOUR_API_URL.com/api/v1/check \
  -H "Content-Type: application/json" \
  -d '{"text": "待检测的文本内容"}'
```

## 📊 Demo 输出示例

```
==================================================
  ThinkCheck Lite 矛盾检测演示
==================================================

输入文本: 这个项目的成本是100元。实际上，这个项目的成本是200元。
          我支持这个决定。我不支持这个决定。

检测到 2 个矛盾:

【矛盾 1】
  类型: antonym
  描述: 反义词矛盾: '支持' 与 '不支持' 冲突
  置信度: 0.8
  句子A: 我支持这个决定
  句子B: 我不支持这个决定

【矛盾 2】
  类型: numeric
  描述: 数字冲突: 100.0元 与 200.0元
  置信度: 0.7
  句子A: 这个项目的成本是100元
  句子B: 实际上，这个项目的成本是200元
```

## 🚀 部署指南

### 后端部署到 Vercel（免费）
1. 安装 Vercel CLI：`npm i -g vercel`
2. 在项目根目录执行：
   ```bash
   vercel --prod
   ```
3. 将生成的 API 地址（如 `https://thinkcheck-lite.vercel.app`）替换到以下文件：
   - `web/index.html` 中的 `API_URL`
   - `extension/background.js` 中的 `API_URL`

### 详细部署步骤
参见 [DEPLOY.md](DEPLOY.md)

## 📁 项目结构

```
thinkcheck-lite/
├── backend/
│   ├── contradiction_engine.py      # 核心矛盾检测引擎
│   ├── api_server.py                # FastAPI 服务入口
│   ├── test_contradiction_engine.py # 单元测试（5个核心用例）
│   └── requirements.txt             # Python 依赖
├── extension/
│   ├── manifest.json                # Chrome 扩展配置
│   ├── background.js                # 后台服务脚本
│   ├── content.js                   # 页面注入脚本
│   └── content.css                  # 扩展样式
├── web/
│   └── index.html                   # 独立网页版
├── demo.py                          # 本地演示脚本
├── vercel.json                      # Vercel 部署配置
├── DEPLOY.md                        # 详细部署指南
└── README.md                        # 本文件
```

## 🧪 测试

运行单元测试（5个核心用例）：
```bash
cd backend
python test_contradiction_engine.py
```

测试覆盖：
- ✅ 正常文本（无矛盾）
- ✅ 反义词矛盾检测
- ✅ 数字冲突检测
- ✅ 时间顺序矛盾检测
- ✅ 边界情况（空文本、过短文本）

## 🧠 理论背景与完整系统

ThinkCheck Lite 是 **ThinkCheck Harmony 完整评估系统**的轻量演示版。

完整系统基于**晶脉哲学**的四重公理：
- **关系本体论** → U（统一性）：检测概念在关系网络中的语义一致性
- **矛盾动力论** → D（发展性）+ A（对抗性）：量化新信息引入节奏与内在矛盾密度
- **实践介入论** → 诊断报告透明化，权重可协商
- **谐振调谐论** → H = λU·U + λD·D - λA·A，系统朝向更高和谐度演化

### 相关项目
| 项目 | 说明 | 链接 |
| :--- | :--- | :--- |
| ThinkCheck Harmony 3.0 | 通用谐振评估SDK（Python） | [查看](https://github.com/luoxuejian000/-thinkcheck-lib-/tree/3.0-harmony-sdk) |
| ThinkCheck 4.0 | 鸿蒙原生AI推理诊断引擎 | [查看](https://github.com/luoxuejian000/-thinkcheck-lib-/tree/4.0-harmony-competition) |

## 🛠️ 技术栈

| 层级 | 技术 | 用途 |
| :--- | :--- | :--- |
| 后端引擎 | Python 3.8+ | 核心矛盾检测逻辑 |
| API 服务 | FastAPI | RESTful 接口 |
| 浏览器扩展 | Chrome Extension Manifest V3 | 右键菜单检测 |
| 网页版 | HTML/CSS/JavaScript | 零门槛体验入口 |
| 部署 | Vercel | 免费一键部署 |

## 🗺️ 路线图

- [x] v1.0.0：反义词、数字、时间矛盾检测
- [ ] v1.1.0：上下文感知的矛盾检测
- [ ] v1.2.0：多语言支持（英文）
- [ ] v1.3.0：导出检测报告功能
- [ ] v2.0.0：集成轻量语义模型，提升准确率

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 [MIT License](LICENSE)。

## 📧 联系方式

- **作者**：李广好 (luoxuejian000)
- **邮箱**：448798112@qq.com
- **项目地址**：https://github.com/luoxuejian000/thinkcheck-lite
- **完整评估系统**：https://github.com/luoxuejian000/-thinkcheck-lib-
```
