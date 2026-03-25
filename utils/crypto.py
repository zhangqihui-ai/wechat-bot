"""
企业微信消息加解密工具
"""
import base64
import hashlib
import random
import socket
import struct
import time
from Crypto.Cipher import AES

from utils.message import MessageParser


class PKCS7Encoder:
    """PKCS7编码器"""
    block_size = 32

    @classmethod
    def encode(cls, text):
        """编码"""
        text_length = len(text)
        amount_to_pad = cls.block_size - (text_length % cls.block_size)
        if amount_to_pad == 0:
            amount_to_pad = cls.block_size
        pad = chr(amount_to_pad)
        return text + pad * amount_to_pad

    @classmethod
    def decode(cls, decrypted):
        """解码"""
        # Python 3: 如果是bytes，decrypted[-1]已经是整数
        if isinstance(decrypted, bytes):
            pad = decrypted[-1]
        else:
            pad = ord(decrypted[-1])
        if pad < 1 or pad > 32:
            pad = 0
        return decrypted[:-pad]


class WeChatCrypto:
    """企业微信消息加解密"""
    
    def __init__(self, token, encoding_aes_key, corp_id):
        """
        初始化
        
        Args:
            token: 企业微信后台设置的Token
            encoding_aes_key: 企业微信后台设置的EncodingAESKey
            corp_id: 企业ID
        """
        self.token = token
        self.corp_id = corp_id
        self.key = base64.b64decode(encoding_aes_key + "=")
        assert len(self.key) == 32

    def get_signature(self, timestamp, nonce, encrypt):
        """
        生成签名
        
        Args:
            timestamp: 时间戳
            nonce: 随机数
            encrypt: 加密消息
            
        Returns:
            签名字符串
        """
        sort_list = [self.token, timestamp, nonce, encrypt]
        sort_list.sort()
        sha = hashlib.sha1()
        sha.update("".join(sort_list).encode())
        return sha.hexdigest()

    def verify_signature(self, signature, timestamp, nonce, encrypt):
        """
        验证签名
        
        Args:
            signature: 签名
            timestamp: 时间戳
            nonce: 随机数
            encrypt: 加密消息
            
        Returns:
            是否验证通过
        """
        return signature == self.get_signature(timestamp, nonce, encrypt)

    def encrypt(self, text):
        """
        加密消息
        
        Args:
            text: 明文消息
            
        Returns:
            加密后的消息
        """
        # 16位随机字符串
        random_str = ''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(16))
        text = text.encode('utf-8')
        # 拼接: 随机字符串 + 消息长度(4字节网络序) + 消息 + corp_id
        text_length = struct.pack("I", socket.htonl(len(text)))
        text = random_str.encode() + text_length + text + self.corp_id.encode()
        # PKCS7填充
        text = PKCS7Encoder.encode(text.decode('latin-1')).encode('latin-1')
        # AES加密
        cipher = AES.new(self.key, AES.MODE_CBC, self.key[:16])
        encrypted = cipher.encrypt(text)
        return base64.b64encode(encrypted).decode()

    def decrypt(self, encrypt):
        """
        解密消息
        
        Args:
            encrypt: 加密消息
            
        Returns:
            解密后的消息和corp_id
        """
        cipher = AES.new(self.key, AES.MODE_CBC, self.key[:16])
        decrypted = cipher.decrypt(base64.b64decode(encrypt))
        # PKCS7去填充
        decrypted = PKCS7Encoder.decode(decrypted)
        # 去除16位随机字符串
        content = decrypted[16:]
        # 获取消息长度
        msg_len = socket.ntohl(struct.unpack("I", content[:4])[0])
        # 获取消息内容
        msg = content[4:4 + msg_len].decode('utf-8')
        # 获取corp_id
        from_corp_id = content[4 + msg_len:].decode('utf-8')
        return msg, from_corp_id

    def parse_message(self, post_data, msg_signature, timestamp, nonce):
        """
        解析消息
        
        Args:
            post_data: POST数据
            msg_signature: 消息签名
            timestamp: 时间戳
            nonce: 随机数
            
        Returns:
            解析后的消息字典
        """
        # 解析XML
        msg_dict = MessageParser.parse(post_data)
        encrypt = msg_dict.get('Encrypt')
        
        # 验证签名
        if not self.verify_signature(msg_signature, timestamp, nonce, encrypt):
            raise ValueError("签名验证失败")
        
        # 解密消息
        xml, from_corp_id = self.decrypt(encrypt)
        
        # 验证corp_id
        if from_corp_id != self.corp_id:
            raise ValueError("Corp ID不匹配")
        
        # 解析解密后的XML
        return MessageParser.parse(xml)

    def encrypt_message(self, reply, nonce, timestamp=None):
        """
        加密回复消息
        
        Args:
            reply: 回复消息XML
            nonce: 随机数
            timestamp: 时间戳
            
        Returns:
            加密后的消息
        """
        if timestamp is None:
            timestamp = str(int(time.time()))
        
        # 加密
        encrypt = self.encrypt(reply)
        
        # 生成签名
        signature = self.get_signature(timestamp, nonce, encrypt)
        
        # 构造返回的XML
        response = f"""<xml>
<Encrypt><![CDATA[{encrypt}]]></Encrypt>
<MsgSignature><![CDATA[{signature}]]></MsgSignature>
<TimeStamp>{timestamp}</TimeStamp>
<Nonce><![CDATA[{nonce}]]></Nonce>
</xml>"""
        return response
