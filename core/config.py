"""
OMEGA INFINITY v1 - DeepSeek Configuration
Núcleo imutável 100% congelado
"""

import os
from typing import Optional

class DeepSeekConfig:
    """Configuração centralizada DeepSeek API"""
    
    # API Credentials - Variáveis de ambiente
    API_KEY: str = os.getenv("DEEPSEEK_API_KEY", "")
    API_BASE: str = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com/v1")
    
    # Modelos disponíveis
    MODELS = {
        "deepseek-chat": "deepseek-chat",           # Chat
        "deepseek-reasoner": "deepseek-reasoner",   # Raciocínio
        "deepseek-coder": "deepseek-coder",         # Codificação
    }
    
    # Parâmetros padrão
    DEFAULT_MODEL = "deepseek-chat"
    DEFAULT_TEMPERATURE = 0.7
    DEFAULT_MAX_TOKENS = 2048
    DEFAULT_TIMEOUT = 30
    
    # Controle de entropia (S → 0)
    ENTROPY_THRESHOLD = 0.20  # Risco máximo
    
    @classmethod
    def validate(cls) -> bool:
        """Valida configuração crítica"""
        if not cls.API_KEY:
            raise ValueError("DEEPSEEK_API_KEY não configurada")
        return True

class CoreAdapter:
    """Adaptador imutável para DeepSeek"""
    
    def __init__(self):
        self.config = DeepSeekConfig()
        self.config.validate()
        self._frozen = True
    
    def __setattr__(self, name, value):
        if hasattr(self, '_frozen') and self._frozen and name != '_frozen':
            raise RuntimeError("CoreAdapter é 100% congelado. Não pode modificar.")
        super().__setattr__(name, value)
    
    @property
    def api_key(self) -> str:
        return self.config.API_KEY
    
    @property
    def api_base(self) -> str:
        return self.config.API_BASE
    
    @property
    def models(self) -> dict:
        return self.config.MODELS

# Instância global imutável
CORE_ADAPTER = CoreAdapter()
