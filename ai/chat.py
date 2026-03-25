"""
AI对话接口
支持对接各种AI服务（OpenAI、文心一言、通义千问等）
"""
import requests
import json


class AIChat:
    """AI对话类"""
    
    def __init__(self, api_key, api_url, model="gpt-3.5-turbo"):
        """
        初始化AI对话
        
        Args:
            api_key: AI服务API密钥
            api_url: AI服务API地址
            model: 模型名称
        """
        self.api_key = api_key
        self.api_url = api_url
        self.model = model
        self.conversation_history = {}  # 保存会话历史，key为用户ID
    
    def chat(self, user_id, message, max_history=10):
        """
        与AI对话
        
        Args:
            user_id: 用户ID
            message: 用户消息
            max_history: 最大历史记录数
            
        Returns:
            AI回复
        """
        if not self.api_key or not self.api_url:
            # 如果没有配置AI，返回默认回复
            return self._get_default_response(message)
        
        try:
            # 获取或创建会话历史
            if user_id not in self.conversation_history:
                self.conversation_history[user_id] = []
            
            # 添加用户消息到历史
            self.conversation_history[user_id].append({
                "role": "user",
                "content": message
            })
            
            # 保持历史记录不超过max_history
            if len(self.conversation_history[user_id]) > max_history:
                self.conversation_history[user_id] = self.conversation_history[user_id][-max_history:]
            
            # 调用AI API
            response = self._call_api(self.conversation_history[user_id])
            
            # 添加AI回复到历史
            self.conversation_history[user_id].append({
                "role": "assistant",
                "content": response
            })
            
            return response
            
        except Exception as e:
            print(f"AI对话错误: {e}")
            import traceback
            traceback.print_exc()
            return self._get_error_response()
    
    def _call_api(self, messages):
        """
        调用AI API
        
        Args:
            messages: 消息列表
            
        Returns:
            AI回复
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 2000
        }
        
        response = requests.post(
            self.api_url,
            headers=headers,
            json=data,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"AI API响应成功: {result}")
            return result['choices'][0]['message']['content']
        else:
            error_msg = f"API调用失败: {response.status_code} - {response.text}"
            print(error_msg)
            raise Exception(error_msg)
    
    def _get_default_response(self, message):
        """获取默认回复（未配置AI时）"""
        # 可以在这里实现一些简单的规则回复
        responses = {
            "你好": "你好！我是企业微信智能机器人，有什么可以帮助你的吗？",
            "帮助": "我可以回答你的问题，支持文本对话。请直接发送你的问题给我。",
            "功能": "我支持：\n1. 文本对话\n2. 群聊和单聊\n3. 智能问答",
        }
        
        # 简单的关键词匹配
        for key, response in responses.items():
            if key in message:
                return response
        
        return "您好！我已收到您的消息。目前AI服务未配置，请管理员配置AI API以启用智能对话功能。"
    
    def _get_error_response(self):
        """获取错误回复"""
        return "抱歉，我暂时无法处理您的请求，请稍后再试。"
    
    def clear_history(self, user_id):
        """清空指定用户的会话历史"""
        if user_id in self.conversation_history:
            del self.conversation_history[user_id]
    
    def clear_all_history(self):
        """清空所有会话历史"""
        self.conversation_history = {}
