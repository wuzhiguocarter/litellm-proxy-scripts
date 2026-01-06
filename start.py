#!/usr/bin/env python3
"""
LiteLLM Proxy 启动脚本（Python 版本）
用于更灵活的配置和日志管理
"""

import os
import sys
import subprocess
from pathlib import Path

def load_env():
    """加载 .env 文件"""
    env_file = Path(__file__).parent / ".env"

    if not env_file.exists():
        print("❌ 错误: .env 文件不存在")
        print("请先复制 .env.example 为 .env 并填入你的 API Keys")
        sys.exit(1)

    # 读取并设置环境变量
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                os.environ[key.strip()] = value.strip()

def check_requirements():
    """检查必要的环境变量和依赖"""
    if not os.environ.get('ANTHROPIC_API_KEY'):
        print("❌ 错误: ANTHROPIC_API_KEY 未设置")
        sys.exit(1)

    if not os.environ.get('LITELLM_MASTER_KEY'):
        print("❌ 错误: LITELLM_MASTER_KEY 未设置")
        sys.exit(1)

    # 检查 litellm 是否安装
    try:
        import litellm
        # 尝试获取版本信息
        try:
            from importlib.metadata import version
            litellm_version = version("litellm")
            print(f"✅ litellm 版本: {litellm_version}")
        except Exception:
            print("✅ litellm 已安装")
    except ImportError:
        print("⚠️  litellm 未安装，正在安装...")
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "litellm[proxy]"
        ])
        print("✅ litellm 安装完成")

def main():
    """主函数"""
    print("🚀 启动 LiteLLM Proxy (Python 版本)...\n")

    # 切换到脚本所在目录
    os.chdir(Path(__file__).parent)

    # 加载环境变量
    load_env()

    # 检查依赖
    check_requirements()

    # 获取配置
    config_file = Path(__file__).parent / "config.yaml"
    port = os.environ.get('LITELLM_PORT', '4000')

    print("✅ 启动参数:")
    print(f"   配置文件: {config_file}")
    print(f"   端口: {port}")
    print(f"   Master Key: {os.environ.get('LITELLM_MASTER_KEY', '')[:8]}...")
    print()

    # 启动 litellm proxy
    cmd = [
        "litellm",
        "--config", str(config_file),
        "--port", port,
        # "--detailed_debug"
    ]

    print(f"执行命令: {' '.join(cmd)}\n")

    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n\n👋 LiteLLM Proxy 已停止")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ 启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
