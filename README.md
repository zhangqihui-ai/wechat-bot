# 企业微信智能机器人

一个功能完整的企业微信智能机器人，支持群聊、单聊，可对接各种AI服务（OpenAI、DeepSeek、文心一言等）进行智能对话。

## ✨ 功能特性

- 🔄 **支持单聊和群聊** - 自动识别消息来源并分别处理
- 🔐 **消息加解密** - 完整实现企业微信消息加密协议
- 🤖 **AI对话接口** - 支持对接 OpenAI、DeepSeek、文心一言等各种AI服务
- 📨 **多消息类型** - 支持文本、图片、语音、视频、位置、链接等消息
- 🎯 **事件处理** - 支持关注、取消关注、进入会话等事件处理
- 💬 **会话历史** - 支持上下文对话，可配置历史记录数
- 🐳 **Docker部署** - 提供完整的Docker部署方案
- 🎨 **易于扩展** - 模块化设计，易于自定义和扩展

## 📋 目录

- [环境要求](#环境要求)
- [快速开始](#快速开始)
- [详细配置](#详细配置)
- [部署方式](#部署方式)
- [使用说明](#使用说明)
- [项目结构](#项目结构)
- [常见问题](#常见问题)

## 环境要求

- Python 3.8+
- 企业微信管理员权限（用于创建应用）
- 公网服务器或内网穿透工具
- （可选）AI服务API密钥

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/zhangqihui-ai/wechat-bot.git
cd wechat-bot
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置企业微信

#### 3.1 获取企业微信配置信息

1. 登录企业微信管理后台：https://work.weixin.qq.com/wework_admin/frame

2. **获取企业ID**：
   - 路径：企业管理 → 企业信息 → 企业ID
   - 复制企业ID（格式：ww开头）

3. **创建应用**：
   - 路径：应用管理 → 自建 → 创建应用
   - 填写应用名称、上传logo
   - 创建后记录 `AgentId` 和 `Secret`

4. **设置接收消息**：
   - 进入应用详情 → 接收消息 → 设置API接收
   - **URL**: `http://你的服务器IP:5000/wechat`
   - **Token**: 自定义设置（建议使用随机字符串，如：`wechat_bot_token_2024`）
   - **EncodingAESKey**: 点击"随机获取"按钮
   - **保存配置**（暂时不要验证，等服务器启动后再验证）

#### 3.2 配置项目

```bash
# 复制配置文件模板
cp .env.example .env

# 编辑配置文件
vi .env
```

填写配置信息：

```env
# 企业微信配置
CORP_ID=ww你的企业ID
AGENT_ID=你的AgentId
AGENT_SECRET=你的应用Secret

# 接收消息配置（从企业微信后台复制）
TOKEN=你设置的Token
ENCODING_AES_KEY=企业微信后台生成的EncodingAESKey

# 服务器配置
HOST=0.0.0.0
PORT=5000
DEBUG=False

# AI配置（可选）
AI_API_KEY=你的AI服务API密钥
AI_API_URL=https://api.deepseek.com/v1/chat/completions
AI_MODEL=deepseek-chat

# Flask环境
FLASK_ENV=production
```

### 4. 启动服务

```bash
# 方式1: 直接运行
python app.py

# 方式2: 使用启动脚本
./run.sh
```

### 5. 验证配置

回到企业微信管理后台，点击"保存"按钮验证URL。如果显示"验证成功"，说明配置正确。

## 详细配置

### AI服务配置

机器人支持对接多种AI服务，以下是常见AI服务的配置示例：

#### DeepSeek（推荐，性价比高）

```env
AI_API_KEY=sk-你的密钥
AI_API_URL=https://api.deepseek.com/v1/chat/completions
AI_MODEL=deepseek-chat
```

#### OpenAI

```env
AI_API_KEY=sk-你的密钥
AI_API_URL=https://api.openai.com/v1/chat/completions
AI_MODEL=gpt-3.5-turbo
```

#### 文心一言

```env
AI_API_KEY=你的access_token
AI_API_URL=https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions
AI_MODEL=ernie-bot
```

#### 通义千问

```env
AI_API_KEY=你的API密钥
AI_API_URL=https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation
AI_MODEL=qwen-turbo
```

### 环境变量说明

| 变量名 | 必填 | 说明 | 示例 |
|--------|------|------|------|
| CORP_ID | ✅ | 企业ID | ww3656ae17de7278e3 |
| AGENT_ID | ✅ | 应用AgentId | 1000002 |
| AGENT_SECRET | ✅ | 应用Secret | B1MaSMQZUnb25sJ7... |
| TOKEN | ✅ | 消息接收Token | wechat_bot_token_2024 |
| ENCODING_AES_KEY | ✅ | 消息加密密钥 | 43位随机字符串 |
| HOST | ❌ | 监听地址 | 0.0.0.0 |
| PORT | ❌ | 监听端口 | 5000 |
| DEBUG | ❌ | 调试模式 | False |
| AI_API_KEY | ❌ | AI服务密钥 | sk-xxx |
| AI_API_URL | ❌ | AI服务地址 | https://api.openai.com/v1/chat/completions |
| AI_MODEL | ❌ | AI模型名称 | gpt-3.5-turbo |

## 部署方式

### 方式1: 直接部署

适合快速测试和开发环境。

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务
python app.py
```

### 方式2: 生产环境部署

使用 Gunicorn 部署，支持多进程、更好的性能。

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务（4个工作进程）
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 方式3: Docker部署（推荐）

适合生产环境，部署简单、环境一致。

```bash
# 构建并启动
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### 方式4: 使用内网穿透

如果没有公网服务器，可以使用内网穿透工具。

#### 使用 ngrok

```bash
# 安装 ngrok
# 访问 https://ngrok.com 注册并下载

# 启动服务
python app.py

# 在另一个终端启动 ngrok
ngrok http 5000
```

将 ngrok 生成的公网地址（如 `https://xxx.ngrok.io`）填入企业微信后台的URL配置中。

#### 使用 frp

```bash
# 配置 frp 客户端
# 编辑 frpc.ini

[common]
server_addr = 你的frp服务器地址
server_port = 7000

[wechat-bot]
type = http
local_ip = 127.0.0.1
local_port = 5000
custom_domains = 你的域名

# 启动 frp
./frpc -c frpc.ini
```

### 方式5: Systemd服务（Linux系统）

创建系统服务，开机自启动。

```bash
# 创建服务文件
sudo vi /etc/systemd/system/wechat-bot.service
```

写入以下内容：

```ini
[Unit]
Description=WeChat Bot Service
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/CodeBuddy/wechat-bot
ExecStart=/usr/bin/python3 /root/CodeBuddy/wechat-bot/app.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

启动服务：

```bash
# 重新加载systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start wechat-bot

# 设置开机自启
sudo systemctl enable wechat-bot

# 查看状态
sudo systemctl status wechat-bot

# 查看日志
sudo journalctl -u wechat-bot -f
```

## 使用说明

### 单聊使用

1. 在企业微信中找到创建的应用
2. 直接发送消息给机器人
3. 机器人会自动回复

### 群聊使用

1. 进入群聊设置 → 群机器人 → 添加机器人
2. 选择创建的应用
3. 在群聊中发送消息，机器人会自动回复

### 自定义回复逻辑

修改 `handlers/message_handler.py` 文件中的 `_handle_text` 方法：

```python
def _handle_text(self, msg_dict):
    """处理文本消息"""
    content = MessageParser.get_message_content(msg_dict)
    
    # 自定义关键词回复
    if "帮助" in content:
        reply = "我可以：\n1. 回答问题\n2. 进行对话\n3. 查询信息"
    elif "天气" in content:
        reply = "抱歉，天气查询功能正在开发中"
    else:
        # 使用AI回复
        reply = self._get_ai_response(sender, content)
    
    return MessageBuilder.build_text_message(sender, self.agent_id, reply)
```

### 清空会话历史

如果需要清空用户的对话历史，可以调用：

```python
ai_chat.clear_history(user_id)  # 清空指定用户
ai_chat.clear_all_history()     # 清空所有用户
```

## 项目结构

```
wechat-bot/
├── app.py                    # 主程序入口
├── config.py                 # 配置管理
├── requirements.txt          # Python依赖
├── Dockerfile               # Docker配置
├── docker-compose.yml       # Docker Compose配置
├── run.sh                   # 启动脚本
├── test_local.py            # 本地测试脚本
├── .env.example             # 环境变量示例
├── .gitignore               # Git忽略配置
├── README.md                # 项目文档
│
├── ai/                      # AI对话模块
│   ├── __init__.py
│   └── chat.py              # AI对话实现
│
├── handlers/                # 消息处理器
│   ├── __init__.py
│   └── message_handler.py   # 消息处理逻辑
│
└── utils/                   # 工具模块
    ├── __init__.py
    ├── crypto.py            # 消息加解密
    └── message.py           # 消息解析构建
```

## 常见问题

### 1. URL验证失败

**问题**：企业微信后台URL验证不通过

**解决方案**：
- 检查服务器防火墙是否开放5000端口
- 确认配置文件中的 TOKEN 和 ENCODING_AES_KEY 与企业微信后台一致
- 查看服务器日志：`tail -f nohup.out` 或 `docker-compose logs -f`
- 确认URL地址正确：`http://服务器IP:5000/wechat`

### 2. 消息收不到

**问题**：机器人不回复消息

**解决方案**：
- 检查应用是否被禁用
- 确认应用的可见范围设置正确
- 查看服务器日志是否有错误
- 检查消息加密配置是否正确

### 3. AI不回复

**问题**：配置了AI但不回复或报错

**解决方案**：
- 检查AI_API_KEY是否正确
- 确认AI_API_URL地址正确
- 测试AI服务是否可用：
  ```bash
  curl -X POST https://api.deepseek.com/v1/chat/completions \
    -H "Authorization: Bearer 你的API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"model":"deepseek-chat","messages":[{"role":"user","content":"你好"}]}'
  ```
- 查看服务器日志中的错误信息

### 4. 端口被占用

**问题**：启动时报端口被占用

**解决方案**：
```bash
# 查看端口占用
lsof -i:5000

# 杀死占用进程
kill -9 PID

# 或修改.env中的PORT配置
PORT=5001
```

### 5. 群消息无响应

**问题**：群聊中机器人不回复

**解决方案**：
- 确认机器人已添加到群聊
- 检查群聊权限设置
- 查看是否需要@机器人才触发（可在代码中修改）

### 6. 内网穿透不稳定

**问题**：使用ngrok等工具经常断开

**解决方案**：
- 使用付费版ngrok获得更稳定的服务
- 考虑使用自己的云服务器
- 使用frp自建内网穿透服务

## 安全建议

1. **保护密钥安全**：
   - 不要将 `.env` 文件提交到版本控制
   - 定期更换企业微信应用的Secret
   - 使用环境变量或密钥管理服务

2. **网络安全**：
   - 使用HTTPS（配置SSL证书）
   - 设置防火墙规则，只允许企业微信服务器IP访问
   - 使用Nginx反向代理

3. **权限控制**：
   - 合理设置应用的可见范围
   - 只授权必要的权限给应用

## 技术支持

- 企业微信官方文档：https://developer.work.weixin.qq.com/document/
- 项目 Issues：https://github.com/zhangqihui-ai/wechat-bot/issues

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

---

**如果这个项目对你有帮助，请给一个 ⭐️ Star 支持一下！**
