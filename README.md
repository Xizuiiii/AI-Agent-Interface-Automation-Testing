# AI Agent Interface Automation Testing

一个轻量级 Python + Pytest 接口自动化测试项目，用于验证基于 DeepSeek Chat Completion API 的任务型 Agent。

项目覆盖三类核心场景：

- 对话接口基础调用、边界参数、异常入参
- 工具调用链路：网络搜索、计算器
- 响应质量断言：空响应、拒绝回答、格式错误、关键词缺失

## 项目结构

```text
.
├── src/
│   └── agent_testing/
│       ├── agent.py              # 任务型 Agent 执行器
│       ├── assertions.py         # 响应断言工具
│       ├── client.py             # DeepSeek API 客户端封装
│       ├── config.py             # 环境变量配置
│       ├── schemas.py            # 返回结构数据模型
│       └── tools.py              # 搜索/计算器工具模拟
├── tests/
│   ├── conftest.py
│   ├── test_agent_tool_calls.py
│   ├── test_chat_completion_api.py
│   └── test_response_quality.py
├── .env.example
├── pytest.ini
└── requirements.txt
```

## API Key 放在哪里

复制 `.env.example` 为 `.env`，把你的 DeepSeek API Key 填到这里：

```bash
DEEPSEEK_API_KEY=你的_api_key
```

也可以直接设置系统环境变量 `DEEPSEEK_API_KEY`。

## 快速开始

1. 克隆项目

```bash
git clone https://github.com/Xizuiiii/AI-Agent-Interface-Automation-Testing.git
cd AI-Agent-Interface-Automation-Testing
```

2. 创建并激活虚拟环境

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. 安装依赖

```bash
pip install -r requirements.txt
pip install -e .
```

4. 配置 API Key

```bash
cp .env.example .env
```

然后编辑 `.env`：

```bash
DEEPSEEK_API_KEY=你的_api_key
```

5. 运行测试

默认运行离线单元测试和 Agent 工具链路测试：

```bash
pytest
```

运行真实 DeepSeek API 测试：

```bash
pytest --run-live
```

## 测试说明

- 不加 `--run-live` 时，项目不会请求真实 DeepSeek API，适合日常开发和简历展示。
- 加 `--run-live` 后，会读取 `DEEPSEEK_API_KEY` 并请求 DeepSeek Chat Completion 接口。
- 工具调用测试使用本地模拟工具，重点验证 Agent 是否在正确场景选择工具、返回结构是否符合预期、最终答案是否包含关键内容。

## 示例命令

```bash
pytest -q
pytest -q tests/test_agent_tool_calls.py
pytest -q --run-live
```
