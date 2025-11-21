"""Configurações centralizadas do projeto."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()


class Config:
    """Classe de configuração do projeto."""

    # Diretórios do projeto
    BASE_DIR = Path(__file__).parent.parent.parent
    UPLOAD_DIR = BASE_DIR / "uploads"
    OUTPUT_DIR = BASE_DIR / "output"

    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # LangSmith
    LANGCHAIN_TRACING = os.getenv("LANGCHAIN_TRACING_V2", "true")
    LANGCHAIN_ENDPOINT = os.getenv("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com")
    LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")
    LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "memo-investment-platform")

    @classmethod
    def validate(cls) -> None:
        """Valida se as configurações necessárias estão presentes."""
        if not cls.OPENAI_API_KEY:
            msg = "OPENAI_API_KEY não encontrada no arquivo .env"
            raise ValueError(msg)
        
        if not cls.LANGCHAIN_API_KEY:
            msg = "LANGCHAIN_API_KEY não encontrada no arquivo .env"
            raise ValueError(msg)
        
        print("✅ Configurações validadas com sucesso!")

    @classmethod
    def setup_directories(cls) -> None:
        """Cria os diretórios necessários se não existirem."""
        cls.UPLOAD_DIR.mkdir(exist_ok=True)
        cls.OUTPUT_DIR.mkdir(exist_ok=True)
        print(f"✅ Diretórios criados: {cls.UPLOAD_DIR}, {cls.OUTPUT_DIR}")
