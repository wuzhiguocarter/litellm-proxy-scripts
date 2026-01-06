# LiteLLM Proxy - Claude Models

基于 LiteLLM 的统一代理服务器，支持 Anthropic Claude 系列模型的统一调用和管理。

## ✨ 特性

- 🚀 **统一接口** - 通过单一代理访问多个 Claude 模型
- 🔄 **智能路由** - 基于使用情况的自动负载均衡
- 🔐 **安全认证** - Master Key 保护机制
- 📊 **可观测性** - 集成 Langfuse 追踪和监控
- ⚡ **高可用** - 自动重试和超时控制
- 🎯 **原生协议** - 保持 Anthropic API 原生协议兼容

## 📋 支持的模型

- `claude-sonnet-4-5-20250929` - Claude Sonnet 4.5（均衡性能）
- `claude-opus-4-5-20251101` - Claude Opus 4.5（最强能力）
- `claude-haiku-4-5-20251001` - Claude Haiku 4.5（快速响应）

## 🚀 快速开始

### 1. 环境准备

确保已安装 Python 3.8+：

```bash
python --version
```

### 2. 克隆项目并安装依赖

```bash
# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
# 复制配置模板
cp .env.example .env

# 编辑 .env 文件，填入你的 API Keys
nano .env  # 或使用你喜欢的编辑器
```

**必需的环境变量：**

```bash
# Anthropic API Key（必需）
ANTHROPIC_API_KEY=sk-ant-xxx
ANTHROPIC_API_BASE=https://api.anthropic.com

# LiteLLM Master Key（必需 - 用于保护代理）
LITELLM_MASTER_KEY=your-secure-master-key

# Langfuse 追踪（可选）
LANGFUSE_SECRET_KEY=sk-lf-xxx
LANGFUSE_PUBLIC_KEY=pk-lf-xxx
LANGFUSE_OTEL_HOST=https://us.cloud.langfuse.com
```

### 4. 启动代理服务器

**方式一：使用 Python 脚本（推荐）**

```bash
python start.py
```

**方式二：使用 Bash 脚本**

```bash
chmod +x run.sh
./run.sh
```

**方式三：直接使用 litellm 命令**

```bash
litellm --config config.yaml --port 4000
```

启动成功后，你将看到：

```
🚀 启动 LiteLLM Proxy (Python 版本)...
✅ litellm 版本: x.x.x
✅ 启动参数:
   配置文件: /path/to/config.yaml
   端口: 4000
   Master Key: sk-xxxx...

Proxy running on http://0.0.0.0:4000
```

## 📖 使用示例

### 基本调用

```bash
curl http://localhost:4000/v1/messages \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-secure-master-key" \
  -d '{
    "model": "claude-sonnet-4-5-20250929",
    "max_tokens": 1024,
    "messages": [
      {
        "role": "user",
        "content": "Hello, Claude!"
      }
    ]
  }'
```

### Python 示例

```python
import requests

response = requests.post(
    "http://localhost:4000/v1/messages",
    headers={
        "Authorization": "Bearer your-secure-master-key",
        "Content-Type": "application/json"
    },
    json={
        "model": "claude-sonnet-4-5-20250929",
        "max_tokens": 1024,
        "messages": [
            {
                "role": "user",
                "content": "解释一下什么是量子计算"
            }
        ]
    }
)

print(response.json())
```

### JavaScript/Node.js 示例

```javascript
const response = await fetch('http://localhost:4000/v1/messages', {
  method: 'POST',
  headers: {
    'Authorization': 'Bearer your-secure-master-key',
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    model: 'claude-sonnet-4-5-20250929',
    max_tokens: 1024,
    messages: [
      {
        role: 'user',
        content: 'What is quantum computing?'
      }
    ]
  })
});

const data = await response.json();
console.log(data);
```

## ⚙️ 配置说明

### config.yaml

```yaml
model_list:
  - model_name: claude-sonnet-4-5-20250929
    litellm_params:
      model: anthropic/claude-sonnet-4-5-20250929
      api_key: os.environ/ANTHROPIC_API_KEY
      api_base: os.environ/ANTHROPIC_API_BASE

litellm_settings:
  # 安全设置
  master_key: os.environ/LITELLM_MASTER_KEY
  drop_params: true
  set_as_provider_only: true  # 保持原生协议

  # 性能设置
  num_retries: 3
  timeout: 120
  routing_strategy: "usage-based-routing"

  # 可观测性
  callbacks: ["langfuse_otel"]
  json_logs: false
```

### 环境变量

| 变量名 | 必需 | 说明 | 默认值 |
|--------|------|------|--------|
| `ANTHROPIC_API_KEY` | ✅ | Anthropic API 密钥 | - |
| `ANTHROPIC_API_BASE` | ✅ | Anthropic API 基础 URL | `https://api.anthropic.com` |
| `LITELLM_MASTER_KEY` | ✅ | LiteLLM 代理的主密钥 | - |
| `LITELLM_PORT` | ❌ | 代理服务器端口 | `4000` |
| `LANGFUSE_SECRET_KEY` | ❌ | Langfuse 密钥 | - |
| `LANGFUSE_PUBLIC_KEY` | ❌ | Langfuse 公钥 | - |
| `HTTP_PROXY` | ❌ | HTTP 代理地址 | - |
| `HTTPS_PROXY` | ❌ | HTTPS 代理地址 | - |

## 🔧 高级配置

### 数据库支持（可选）

如果要跟踪使用情况和成本：

```bash
# .env
DATABASE_URL=postgresql://user:password@localhost:5432/litellm
```

```bash
# 安装数据库驱动
pip install psycopg2-binary
```

### Redis 支持（可选）

用于速率限制和缓存：

```bash
# .env
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=your_redis_password
```

```bash
# 安装 Redis 客户端
pip install redis
```

### 自定义端口

```bash
# .env
LITELLM_PORT=8080
```

## 📦 项目结构

```
.
├── start.py              # Python 启动脚本（推荐）
├── run.sh                # Bash 启动脚本
├── config.yaml           # LiteLLM 配置文件
├── requirements.txt      # Python 依赖
├── .env.example          # 环境变量模板
├── .env                  # 环境变量配置（不提交到 Git）
├── .gitignore           # Git 忽略文件
└── README.md            # 项目文档
```

## 🛠️ 开发

### 运行测试

```bash
# 确保 .env 文件已配置
python start.py
```

### 调试模式

修改 [start.py](start.py:84) 取消注释：

```python
cmd = [
    "litellm",
    "--config", str(config_file),
    "--port", port,
    "--detailed_debug"  # 启用详细调试
]
```

## 🐛 常见问题

### Q: 启动时报错 `.env 文件不存在`

**A:** 请先复制 `.env.example` 为 `.env` 并填入必要的配置：

```bash
cp .env.example .env
```

### Q: 连接 Anthropic API 超时

**A:** 可能需要配置代理，在 `.env` 中添加：

```bash
HTTP_PROXY=http://your-proxy:port
HTTPS_PROXY=http://your-proxy:port
```

### Q: 如何修改端口？

**A:** 在 `.env` 文件中设置 `LITELLM_PORT` 环境变量：

```bash
LITELLM_PORT=8080
```

## 📚 相关资源

- [LiteLLM 官方文档](https://docs.litellm.ai/)
- [Anthropic Claude API 文档](https://docs.anthropic.com/)
- [Langfuse 文档](https://langfuse.com/)

## 📄 许可证

本项目采用 MIT 许可证。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**注意:** 请妥善保管你的 API Keys 和 Master Key，不要将 `.env` 文件提交到版本控制系统。
