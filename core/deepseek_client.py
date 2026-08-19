"""
OMEGA INFINITY v1 - DeepSeek Client
Camada adaptativa de comunicação com DeepSeek API
"""

import httpx
import json
from typing import Optional, Dict, Any, List
from datetime import datetime
from core.config import CORE_ADAPTER

class DeepSeekClient:
    """Cliente robusto para DeepSeek API"""
    
    def __init__(self):
        self.adapter = CORE_ADAPTER
        self.client = httpx.AsyncClient(
            base_url=self.adapter.api_base,
            timeout=30,
            headers={"Authorization": f"Bearer {self.adapter.api_key}"}
        )
        self.request_log = []
    
    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: str = "deepseek-chat",
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ) -> Dict[str, Any]:
        """
        Executa chamada chat com DeepSeek
        
        Args:
            messages: Lista de mensagens [{"role": "user/assistant", "content": "..."}]
            model: Modelo a usar
            temperature: Criatividade (0-1)
            max_tokens: Tokens máximos
        
        Returns:
            Resposta estruturada do DeepSeek
        """
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        
        try:
            response = await self.client.post(
                "/chat/completions",
                json=payload
            )
            response.raise_for_status()
            
            result = response.json()
            self._log_request("chat", payload, result)
            
            return result
        
        except httpx.HTTPError as e:
            error_response = {
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "status": "failed"
            }
            self._log_request("chat", payload, error_response)
            raise
    
    async def reasoning(
        self,
        prompt: str,
        model: str = "deepseek-reasoner",
        max_tokens: int = 4096,
    ) -> Dict[str, Any]:
        """
        Usa modelo reasoning para problemas complexos
        
        Args:
            prompt: Problema a resolver
            model: Modelo reasoning
            max_tokens: Tokens para raciocínio
        
        Returns:
            Resposta com raciocínio detalhado
        """
        messages = [{"role": "user", "content": prompt}]
        
        return await self.chat(
            messages=messages,
            model=model,
            temperature=0.0,  # Reasoning é determinístico
            max_tokens=max_tokens
        )
    
    async def code(
        self,
        instruction: str,
        language: str = "python",
        context: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Gera código com DeepSeek Coder
        
        Args:
            instruction: O que gerar
            language: Linguagem (python, javascript, etc)
            context: Contexto adicional
        
        Returns:
            Código gerado
        """
        prompt = f"""Linguagem: {language}
Instrução: {instruction}
"""
        if context:
            prompt += f"Contexto: {context}"
        
        messages = [{"role": "user", "content": prompt}]
        
        return await self.chat(
            messages=messages,
            model="deepseek-coder",
            temperature=0.3,
            max_tokens=4096
        )
    
    def _log_request(self, method: str, request: Dict, response: Dict):
        """Registra requisições para auditoria"""
        self.request_log.append({
            "timestamp": datetime.now().isoformat(),
            "method": method,
            "request": request,
            "response": response
        })
    
    async def close(self):
        """Fecha cliente HTTP"""
        await self.client.aclose()

# Factory global
async def get_deepseek_client() -> DeepSeekClient:
    """Retorna instância do cliente DeepSeek"""
    return DeepSeekClient()
