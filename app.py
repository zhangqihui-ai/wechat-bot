"""
企业微信智能机器人主程序
支持群聊、单聊，可对接AI服务进行智能对话
"""
import os
import random
import string
from flask import Flask, request, abort

from config import get_config
from utils.crypto import WeChatCrypto
from utils.message import MessageParser
from handlers.message_handler import MessageHandler
from ai.chat import AIChat

# 创建Flask应用
app = Flask(__name__)

# 加载配置
config = get_config()

# 初始化企业微信加解密工具
crypto = WeChatCrypto(
    token=config.TOKEN,
    encoding_aes_key=config.ENCODING_AES_KEY,
    corp_id=config.CORP_ID
)

# 初始化AI对话（如果配置了AI）
ai_chat = None
if config.AI_API_KEY and config.AI_API_URL:
    ai_chat = AIChat(
        api_key=config.AI_API_KEY,
        api_url=config.AI_API_URL,
        model=config.AI_MODEL
    )
    print("AI服务已启用")
else:
    print("AI服务未配置，将使用默认回复")

# 初始化消息处理器
message_handler = MessageHandler(
    agent_id=config.AGENT_ID,
    ai_chat=ai_chat
)


@app.route('/wechat', methods=['GET', 'POST'])
def wechat():
    """
    企业微信回调接口
    
    GET: 验证URL有效性
    POST: 接收消息
    """
    if request.method == 'GET':
        # URL验证
        return _verify_url()
    else:
        # 接收消息
        return _handle_message()


def _verify_url():
    """
    验证URL有效性
    企业微信在设置回调URL时会发送验证请求
    """
    try:
        msg_signature = request.args.get('msg_signature')
        timestamp = request.args.get('timestamp')
        nonce = request.args.get('nonce')
        echostr = request.args.get('echostr')
        
        # 验证签名
        if not crypto.verify_signature(msg_signature, timestamp, nonce, echostr):
            print("签名验证失败")
            abort(403)
        
        # 解密echostr得到明文
        echo_content, corp_id = crypto.decrypt(echostr)
        
        # 返回解密后的内容
        return echo_content
        
    except Exception as e:
        print(f"URL验证失败: {e}")
        abort(500)


def _handle_message():
    """
    处理企业微信消息
    """
    try:
        # 获取请求参数
        msg_signature = request.args.get('msg_signature')
        timestamp = request.args.get('timestamp')
        nonce = request.args.get('nonce')
        
        # 获取POST数据
        post_data = request.data.decode('utf-8')
        
        # 解析并解密消息
        msg_dict = crypto.parse_message(
            post_data,
            msg_signature,
            timestamp,
            nonce
        )
        
        print(f"收到消息: {msg_dict}")
        
        # 处理消息
        reply_xml = message_handler.handle(msg_dict)
        
        # 如果有回复，加密后返回
        if reply_xml:
            # 生成随机nonce
            reply_nonce = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(10))
            # 加密回复消息
            encrypted_reply = crypto.encrypt_message(reply_xml, reply_nonce, timestamp)
            return encrypted_reply
        else:
            # 某些事件不需要回复
            return 'success'
            
    except Exception as e:
        print(f"消息处理失败: {e}")
        import traceback
        traceback.print_exc()
        return 'error'


@app.route('/health', methods=['GET'])
def health():
    """健康检查接口"""
    return {'status': 'ok'}


@app.route('/', methods=['GET'])
def index():
    """首页"""
    return """
    <h1>企业微信智能机器人</h1>
    <p>服务已启动</p>
    <p>回调地址: /wechat</p>
    """


if __name__ == '__main__':
    # 验证配置
    try:
        config.validate()
        print("配置验证通过")
    except ValueError as e:
        print(f"配置错误: {e}")
        print("请检查.env配置文件")
        exit(1)
    
    # 启动服务
    print(f"启动服务: {config.HOST}:{config.PORT}")
    app.run(
        host=config.HOST,
        port=config.PORT,
        debug=config.DEBUG
    )
