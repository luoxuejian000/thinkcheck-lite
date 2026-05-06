# ThinkCheck Lite 部署指南

> 🚀 零基础用户也能在5分钟内完成部署

## 前置准备

确保你已安装：
- Python 3.8+
- Git
- Chrome 浏览器

---

## 步骤1：注册 Vercel 并安装 CLI

### 1.1 注册 Vercel 账号
1. 打开 [Vercel 官网](https://vercel.com/)
2. 使用 GitHub/GitLab/Bitbucket 账号登录或注册

### 1.2 安装 Vercel CLI
打开终端（Windows 用户打开 PowerShell），执行：

```bash
npm install -g vercel
```

> 如果没有安装 Node.js，请先安装：[https://nodejs.org/](https://nodejs.org/)

### 1.3 登录 Vercel
```bash
vercel login
```

按提示打开浏览器完成登录。

---

## 步骤2：部署后端 API

1. 进入项目目录：
```bash
cd thinkcheck-lite
```

2. 部署到 Vercel：
```bash
vercel --prod
```

3. 按提示操作：
   - **Set up and deploy?** → 回车确认
   - **Link to existing project?** → N（新建项目）
   - **Enter project name** → 回车使用默认名称
   - **In which directory is your code located?** → 回车（当前目录）
   - **Want to modify the settings?** → N

4. 等待部署完成，复制显示的 **Production URL**（如 `https://thinkcheck-lite.vercel.app`）

---

## 步骤3：修改 API 地址

### 3.1 修改 web/index.html
1. 用编辑器打开 `web/index.html`
2. 找到第 466 行（或搜索 `API_URL`）
3. 将 `https://YOUR_API_URL.com/api/v1/check` 替换为你的 Vercel URL：
```javascript
const API_URL = "https://your-project.vercel.app/api/v1/check";
```

### 3.2 修改 extension/background.js
1. 用编辑器打开 `extension/background.js`
2. 找到第 4 行
3. 将 `https://YOUR_API_URL.com/api/v1/check` 替换为你的 Vercel URL：
```javascript
const API_URL = "https://your-project.vercel.app/api/v1/check";
```

---

## 步骤4：加载 Chrome 扩展

1. 打开 Chrome 浏览器
2. 在地址栏输入 `chrome://extensions/`
3. 开启右上角的 **开发者模式**
4. 点击 **加载已解压的扩展程序**
5. 选择项目中的 `extension/` 文件夹

扩展安装成功后，会在浏览器工具栏看到 ThinkCheck Lite 图标。

---

## 步骤5：测试

### 测试网页版
1. 使用 Vercel 部署静态页面（可选）：
```bash
vercel --prod --src "web" --dest "web"
```
或直接用浏览器打开 `web/index.html` 文件

2. 在文本框中输入测试文本，点击「检查矛盾」

### 测试插件版
1. 打开任意网页（如百度）
2. 选中一段文本（建议包含矛盾的文本）
3. 右键选择「用 ThinkCheck 检查矛盾」
4. 等待结果面板弹出

---

## 测试用例

### 测试反义词矛盾
```
这个产品是好的。但是，这个产品不是好的。
```

### 测试数字冲突
```
这个项目的成本是100元。实际上，这个项目的成本是200元。
```

### 测试时间顺序矛盾
```
最后，我们需要完成准备工作。首先，开始执行主要任务。
```

---

## 运行单元测试

进入 backend 目录执行测试：

```bash
cd backend
python test_contradiction_engine.py
```

预期输出：
```
test_antonym_contradiction ... ok
test_empty_and_short_text ... ok
test_numeric_conflict ... ok
test_normal_text_no_contradiction ... ok
test_temporal_order_contradiction ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
```

---

## 常见问题

### Q1: 部署失败
- 确保 `vercel.json` 文件存在且配置正确
- 确保 `backend/requirements.txt` 存在

### Q2: API 调用失败
- 检查 API URL 是否正确
- 检查 Vercel 部署状态（登录 Vercel 后台查看）

### Q3: 扩展无法加载
- 确保 `extension/manifest.json` 中 `manifest_version` 为 3
- 确保图标文件路径正确

---

## 项目结构

```
thinkcheck-lite/
├── backend/           # 后端 API
│   ├── api_server.py     # FastAPI 服务
│   ├── contradiction_engine.py  # 矛盾检测引擎
│   ├── requirements.txt         # 依赖列表
│   └── test_contradiction_engine.py  # 测试用例
├── extension/         # Chrome 扩展
│   ├── manifest.json      # 扩展配置
│   ├── background.js      # 后台脚本
│   ├── content.js         # 内容脚本
│   ├── content.css        # 样式文件
│   └── icons/             # 图标目录
├── web/               # 网页版
│   └── index.html         # 主页面
├── vercel.json        # Vercel 配置
└── README.md          # 项目说明
```

---

## 完整系统

如需完整的 U/D/A/H 四维评估、概念漂移检测等功能，请查看：
- [ThinkCheck Harmony 3.0 SDK](https://github.com/luoxuejian000/-thinkcheck-lib-/tree/3.0-harmony-sdk)
- [ThinkCheck Harmony 4.0](https://github.com/luoxuejian000/-thinkcheck-lib-/tree/4.0-harmony-competition)