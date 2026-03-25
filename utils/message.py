"""
企业微信消息处理工具
"""
import xmltodict
import time


class MessageParser:
    """消息解析器"""
    
    @staticmethod
    def parse(xml_data):
        """
        解析XML消息
        
        Args:
            xml_data: XML字符串
            
        Returns:
            消息字典
        """
        try:
            msg_dict = xmltodict.parse(xml_data)
            return msg_dict.get('xml', msg_dict)
        except Exception as e:
            raise ValueError(f"XML解析失败: {e}")

    @staticmethod
    def get_message_type(msg_dict):
        """获取消息类型"""
        return msg_dict.get('MsgType')

    @staticmethod
    def get_message_content(msg_dict):
        """获取消息内容"""
        return msg_dict.get('Content', '')

    @staticmethod
    def get_sender(msg_dict):
        """获取发送者ID"""
        return msg_dict.get('FromUserName')

    @staticmethod
    def get_receiver(msg_dict):
        """获取接收者ID"""
        return msg_dict.get('ToUserName')

    @staticmethod
    def is_group_message(msg_dict):
        """判断是否为群消息"""
        # 群消息的FromUserName格式为: 群ID/用户ID
        from_user = msg_dict.get('FromUserName', '')
        return '/' in from_user

    @staticmethod
    def get_group_info(msg_dict):
        """
        获取群消息信息
        
        Returns:
            (群ID, 用户ID) 或 (None, None)
        """
        from_user = msg_dict.get('FromUserName', '')
        if '/' in from_user:
            parts = from_user.split('/')
            return parts[0], parts[1]
        return None, None


class MessageBuilder:
    """消息构建器"""
    
    @staticmethod
    def build_text_message(to_user, from_user, content):
        """
        构建文本消息
        
        Args:
            to_user: 接收者ID
            from_user: 发送者ID（应用的AgentId）
            content: 消息内容
            
        Returns:
            XML字符串
        """
        timestamp = int(time.time())
        return f"""<xml>
   <ToUserName><![CDATA[{to_user}]]></ToUserName>
   <FromUserName><![CDATA[{from_user}]]></FromUserName>
   <CreateTime>{timestamp}</CreateTime>
   <MsgType><![CDATA[text]]></MsgType>
   <Content><![CDATA[{content}]]></Content>
</xml>"""

    @staticmethod
    def build_image_message(to_user, from_user, media_id):
        """
        构建图片消息
        
        Args:
            to_user: 接收者ID
            from_user: 发送者ID
            media_id: 图片素材ID
            
        Returns:
            XML字符串
        """
        timestamp = int(time.time())
        return f"""<xml>
   <ToUserName><![CDATA[{to_user}]]></ToUserName>
   <FromUserName><![CDATA[{from_user}]]></FromUserName>
   <CreateTime>{timestamp}</CreateTime>
   <MsgType><![CDATA[image]]></MsgType>
   <Image>
       <MediaId><![CDATA[{media_id}]]></MediaId>
   </Image>
</xml>"""

    @staticmethod
    def build_markdown_message(to_user, from_user, content):
        """
        构建Markdown消息
        
        Args:
            to_user: 接收者ID
            from_user: 发送者ID
            content: Markdown内容
            
        Returns:
            XML字符串
        """
        timestamp = int(time.time())
        return f"""<xml>
   <ToUserName><![CDATA[{to_user}]]></ToUserName>
   <FromUserName><![CDATA[{from_user}]]></FromUserName>
   <CreateTime>{timestamp}</CreateTime>
   <MsgType><![CDATA[markdown]]></MsgType>
   <Content><![CDATA[{content}]]></Content>
</xml>"""
