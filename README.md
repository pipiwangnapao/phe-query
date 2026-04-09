# 🔍 苯丙氨酸含量查询应用

一个手机友好的 Web 应用，用于查询食物中的苯丙氨酸含量。优先从本地数据库查询，数据不存在时自动使用 DeepSeek AI 智能查询。

## ✨ 功能特点

- 📱 **手机优化**: 响应式设计，完美适配手机屏幕
- 🗄️ **本地数据库**: 包含 700+ 种食物的可靠数据
- 🤖 **AI 智能查询**: 数据库没有的食物，自动使用 DeepSeek AI 查询
- 🔍 **模糊搜索**: 支持部分匹配，快速找到相关食物
- 📊 **结果清晰**: 区分数据库结果和 AI 结果，标注数据来源

## 🚀 快速开始

### 1. 安装依赖

确保你已安装 Python 3.8+，然后运行：

```bash
cd /Users/wangnan/Desktop/phe-query
pip3 install -r requirements.txt
```

### 2. 配置 DeepSeek API Key（可选）

如果需要 AI 查询功能，需要配置 API Key：

1. 访问 https://platform.deepseek.com/ 注册账号
2. 获取 API Key
3. 复制 `.env.example` 为 `.env`：
   ```bash
   cp .env.example .env
   ```
4. 编辑 `.env` 文件，填入你的 API Key：
   ```
   DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxx
   ```

> 💡 注意：如果不配置 API Key，应用仍可正常工作，但仅能查询数据库中的食物。

### 3. 启动应用

```bash
python3 app.py
```

看到以下提示表示启动成功：

```
============================================================
苯丙氨酸查询服务已启动
============================================================
数据库包含 XXX 种食物
访问地址: http://localhost:5000
手机访问: http://[你的电脑IP]:5000
============================================================
```

### 4. 手机访问

#### 方法1：通过 IP 地址访问（推荐）

1. 确保手机和电脑在同一个 Wi-Fi 网络
2. 查看电脑的 IP 地址：
   - Mac/Linux: 打开终端输入 `ifconfig | grep "inet "`
   - Windows: 打开命令提示符输入 `ipconfig`
3. 在手机浏览器输入: `http://电脑IP:5000`
   例如: `http://192.168.1.100:5000`

#### 方法2：添加到主屏幕（推荐）

在手机浏览器打开后：
- **iPhone**: 点击分享按钮 → "添加到主屏幕"
- **Android**: 点击菜单 → "添加到主屏幕"

这样就像安装了一个 App！

## 📖 使用说明

1. **查询食物**: 在搜索框输入食物名称（如"小麦粉"、"牛奶"）
2. **查看结果**:
   - 🟢 **绿色标签（数据库）**: 来自可靠数据源
   - 🟠 **橙色标签（AI）**: 由 AI 生成，仅供参考
3. **解读数据**: 显示的数值单位为 **mg/100g**（每100克可食部分）

## 📁 项目结构

```
phe-query/
├── app.py                          # Flask 后端应用
├── templates/
│   └── index.html                  # 前端界面
├── requirements.txt                # Python 依赖
├── .env.example                    # 环境变量示例
├── .env                           # 环境变量（需自行创建）
└── README.md                       # 本文档
```

## 🔧 部署到服务器（可选）

如果想让应用24小时在线，可以部署到云服务器：

### 使用 Railway / Render / Fly.io（免费）

1. 注册账号并连接 GitHub
2. 创建 `Procfile`:
   ```
   web: python app.py
   ```
3. 在平台配置环境变量 `DEEPSEEK_API_KEY`
4. 部署完成后获得永久访问链接

### 使用自己的服务器

```bash
# 安装 gunicorn
pip3 install gunicorn

# 启动应用（生产模式）
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## ⚠️ 注意事项

1. **数据准确性**: 数据库数据来自可靠来源，AI 生成结果仅供参考
2. **医疗建议**: 本应用不能替代专业医疗建议，请咨询医生或营养师
3. **API 费用**: DeepSeek API 按使用量计费，请注意费用控制
4. **网络安全**: 如果部署到公网，建议添加访问密码或限流保护

## 🐛 常见问题

### Q: 无法加载 Excel 数据？
A: 检查 `app.py` 中的 `EXCEL_PATH` 是否正确指向 Excel 文件。

### Q: AI 查询不工作？
A: 确认 `.env` 文件中的 `DEEPSEEK_API_KEY` 配置正确。

### Q: 手机无法访问？
A: 确保手机和电脑在同一 Wi-Fi，并检查防火墙设置。

## 📝 更新日志

### v1.0.0 (2026-04-09)
- ✅ 初始版本
- ✅ 本地数据库查询
- ✅ DeepSeek AI 集成
- ✅ 手机优化界面

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

Made with ❤️ by Claude Code
