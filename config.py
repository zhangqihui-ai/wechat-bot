"""
企业微信机器人配置文件
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """基础配置"""
    # 企业微信配置
    # 获取方式：企业管理 -> 企业信息 -> 企业ID
    CORP_ID = os.getenv('CORP_ID', '')
    
    # 应用配置
    # 获取方式：应用管理 -> 选择应用 -> AgentId和Secret
    AGENT_ID = os.getenv('AGENT_ID', '')
    AGENT_SECRET = os.getenv('AGENT_SECRET', '')
    
    # 接收消息配置
    # 获取方式：应用管理 -> 选择应用 -> 接收消息 -> 设置API接收
    # Token和EncodingAESKey需要自己设置
    TOKEN = os.getenv('TOKEN', '')
    ENCODING_AES_KEY = os.getenv('ENCODING_AES_KEY', '')
    
    # 服务器配置
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    
    # AI配置（可选）
    # 可以对接各种AI服务，如OpenAI、文心一言等
    AI_API_KEY = os.getenv('AI_API_KEY', '')
    AI_API_URL = os.getenv('AI_API_URL', '')
    AI_MODEL = os.getenv('AI_MODEL', 'gpt-3.5-turbo')
    
    @classmethod
    def validate(cls):
        """验证必要配置是否存在"""
        required = ['CORP_ID', 'AGENT_ID', 'AGENT_SECRET', 'TOKEN', 'ENCODING_AES_KEY']
        missing = [key for key in required if not getattr(cls, key)]
        if missing:
            raise ValueError(f"缺少必要配置: {', '.join(missing)}")
        return True


class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True


class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False


# 配置映射
config_map = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': Config
}


def get_config():
    """获取当前环境配置"""
    env = os.getenv('FLASK_ENV', 'default')
    return config_map.get(env, Config)
