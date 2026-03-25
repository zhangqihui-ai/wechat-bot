#!/bin/bash

# 企业微信机器人启动脚本

# 检查.env文件
if [ ! -f .env ]; then
    echo "错误: 未找到.env配置文件"
    echo "请复制.env.example为.env并填写配置"
    exit 1
fi

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "安装依赖..."
pip install -r requirements.txt

# 启动服务
echo "启动服务..."
python app.py
