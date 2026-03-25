"""
企业微信消息处理器
"""
from utils.message import MessageParser, MessageBuilder


class MessageHandler:
    """消息处理器"""
    
    def __init__(self, agent_id, ai_chat=None):
        """
        初始化消息处理器
        
        Args:
            agent_id: 应用AgentId
            ai_chat: AI对话实例
        """
        self.agent_id = agent_id
        self.ai_chat = ai_chat
    
    def handle(self, msg_dict):
        """
        处理消息
        
        Args:
            msg_dict: 消息字典
            
        Returns:
            回复消息XML
        """
        msg_type = MessageParser.get_message_type(msg_dict)
        
        # 根据消息类型选择处理方法
        handler_map = {
            'text': self._handle_text,
            'image': self._handle_image,
            'voice': self._handle_voice,
            'video': self._handle_video,
            'location': self._handle_location,
            'link': self._handle_link,
            'event': self._handle_event,
        }
        
        handler = handler_map.get(msg_type, self._handle_unknown)
        return handler(msg_dict)
    
    def _handle_text(self, msg_dict):
        """处理文本消息"""
        content = MessageParser.get_message_content(msg_dict)
        sender = MessageParser.get_sender(msg_dict)
        receiver = MessageParser.get_receiver(msg_dict)
        
        # 判断是否为群消息
        is_group = MessageParser.is_group_message(msg_dict)
        
        if is_group:
            # 群消息处理
            group_id, user_id = MessageParser.get_group_info(msg_dict)
            print(f"收到群消息 - 群:{group_id}, 用户:{user_id}, 内容:{content}")
            
            # 在群聊中，可以设置触发词，例如 @机器人
            # 这里简单处理，所有消息都回复
            # 实际使用时可以根据需求修改
            reply_content = self._get_ai_response(user_id or sender, content)
        else:
            # 单聊消息处理
            print(f"收到单聊消息 - 用户:{sender}, 内容:{content}")
            reply_content = self._get_ai_response(sender, content)
        
        print(f"准备回复: {reply_content[:100] if len(reply_content) > 100 else reply_content}")
        
        # 构建回复消息
        # 注意：回复消息中，ToUserName为发送者，FromUserName为接收者（应用）
        reply_xml = MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
        print(f"回复XML: {reply_xml[:200]}")
        return reply_xml
    
    def _handle_image(self, msg_dict):
        """处理图片消息"""
        sender = MessageParser.get_sender(msg_dict)
        reply_content = "我收到了您的图片，但暂时不支持图片处理。"
        return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
    
    def _handle_voice(self, msg_dict):
        """处理语音消息"""
        sender = MessageParser.get_sender(msg_dict)
        reply_content = "我收到了您的语音，但暂时不支持语音处理。"
        return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
    
    def _handle_video(self, msg_dict):
        """处理视频消息"""
        sender = MessageParser.get_sender(msg_dict)
        reply_content = "我收到了您的视频，但暂时不支持视频处理。"
        return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
    
    def _handle_location(self, msg_dict):
        """处理位置消息"""
        sender = MessageParser.get_sender(msg_dict)
        location = msg_dict.get('Label', '未知位置')
        reply_content = f"我收到了您的位置：{location}"
        return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
    
    def _handle_link(self, msg_dict):
        """处理链接消息"""
        sender = MessageParser.get_sender(msg_dict)
        title = msg_dict.get('Title', '')
        reply_content = f"我收到了您的链接：{title}"
        return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
    
    def _handle_event(self, msg_dict):
        """处理事件消息"""
        event = msg_dict.get('Event')
        sender = MessageParser.get_sender(msg_dict)
        
        if event == 'subscribe':
            # 关注事件
            reply_content = "欢迎关注！我是企业微信智能机器人，有什么可以帮助你的吗？"
            return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
        elif event == 'unsubscribe':
            # 取消关注事件
            print(f"用户 {sender} 取消关注")
            return None
        elif event == 'enter_chat':
            # 进入会话事件
            reply_content = "您好！有什么可以帮助您的吗？"
            return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
        else:
            print(f"未处理的事件类型: {event}")
            return None
    
    def _handle_unknown(self, msg_dict):
        """处理未知消息类型"""
        sender = MessageParser.get_sender(msg_dict)
        msg_type = MessageParser.get_message_type(msg_dict)
        print(f"收到未知消息类型: {msg_type}")
        reply_content = "抱歉，我暂时不支持这种消息类型。"
        return MessageBuilder.build_text_message(sender, self.agent_id, reply_content)
    
    def _get_ai_response(self, user_id, message):
        """获取AI回复"""
        print(f"调用AI获取回复 - 用户:{user_id}, 消息:{message}")
        if self.ai_chat:
            try:
                reply = self.ai_chat.chat(user_id, message)
                print(f"AI回复成功: {reply[:100] if len(reply) > 100 else reply}")
                return reply
            except Exception as e:
                print(f"AI调用异常: {e}")
                import traceback
                traceback.print_exc()
                return f"抱歉，AI服务暂时不可用: {str(e)}"
        else:
            # 如果没有AI服务，返回简单回复
            return f"收到您的消息：{message}\n\n如需启用智能对话，请联系管理员配置AI服务。"
