"""
本地测试脚本
用于测试消息处理逻辑，不需要实际连接企业微信
"""
from utils.message import MessageParser, MessageBuilder
from handlers.message_handler import MessageHandler
from ai.chat import AIChat

# 模拟配置
AGENT_ID = "test_agent"

# 创建消息处理器（不使用AI）
handler = MessageHandler(agent_id=AGENT_ID, ai_chat=None)

def test_text_message():
    """测试文本消息"""
    print("\n=== 测试文本消息 ===")
    msg_dict = {
        'ToUserName': 'agent_id',
        'FromUserName': 'user123',
        'CreateTime': '1234567890',
        'MsgType': 'text',
        'Content': '你好',
        'MsgId': '123456'
    }
    
    reply = handler.handle(msg_dict)
    print(f"用户消息: 你好")
    print(f"机器人回复:\n{reply}")


def test_group_message():
    """测试群消息"""
    print("\n=== 测试群消息 ===")
    msg_dict = {
        'ToUserName': 'agent_id',
        'FromUserName': 'group123/user456',  # 群消息格式
        'CreateTime': '1234567890',
        'MsgType': 'text',
        'Content': '大家好',
        'MsgId': '123457'
    }
    
    reply = handler.handle(msg_dict)
    print(f"群消息: 大家好")
    print(f"机器人回复:\n{reply}")


def test_event_message():
    """测试事件消息"""
    print("\n=== 测试关注事件 ===")
    msg_dict = {
        'ToUserName': 'agent_id',
        'FromUserName': 'user123',
        'CreateTime': '1234567890',
        'MsgType': 'event',
        'Event': 'subscribe'
    }
    
    reply = handler.handle(msg_dict)
    print(f"事件: 关注")
    print(f"机器人回复:\n{reply}")


def test_with_ai():
    """测试AI对话"""
    print("\n=== 测试AI对话（需要配置AI API）===")
    
    # 如果你想测试AI功能，需要配置真实的API
    # ai_chat = AIChat(
    #     api_key="your_api_key",
    #     api_url="https://api.openai.com/v1/chat/completions",
    #     model="gpt-3.5-turbo"
    # )
    # handler_with_ai = MessageHandler(agent_id=AGENT_ID, ai_chat=ai_chat)
    
    # msg_dict = {
    #     'ToUserName': 'agent_id',
    #     'FromUserName': 'user123',
    #     'CreateTime': '1234567890',
    #     'MsgType': 'text',
    #     'Content': '介绍一下你自己',
    #     'MsgId': '123458'
    # }
    
    # reply = handler_with_ai.handle(msg_dict)
    # print(f"用户消息: 介绍一下你自己")
    # print(f"机器人回复:\n{reply}")
    
    print("AI测试已跳过（需要配置API）")


if __name__ == '__main__':
    print("=" * 50)
    print("企业微信机器人本地测试")
    print("=" * 50)
    
    test_text_message()
    test_group_message()
    test_event_message()
    test_with_ai()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)
