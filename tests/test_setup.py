"""Testes para o módulo de configuração."""

import os
from pathlib import Path

import pytest

from memo_investment_platform.config import Config


def test_config_directories_exist() -> None:
    """Testa se os diretórios são criados corretamente."""
    Config.setup_directories()
    
    assert Config.UPLOAD_DIR.exists()
    assert Config.OUTPUT_DIR.exists()
    assert Config.UPLOAD_DIR.is_dir()
    assert Config.OUTPUT_DIR.is_dir()


def test_config_base_dir_is_path() -> None:
    """Testa se BASE_DIR é um Path válido."""
    assert isinstance(Config.BASE_DIR, Path)
    assert Config.BASE_DIR.exists()


def test_config_validation_without_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    """Testa validação quando chaves não estão presentes."""
    # Remover as chaves do ambiente E da classe Config
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(Config, "OPENAI_API_KEY", None)
    
    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        Config.validate()


def test_config_validation_without_langsmith_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """Testa validação quando LANGCHAIN_API_KEY não está presente."""
    # Garantir que OPENAI_API_KEY existe mas LANGCHAIN_API_KEY não
    monkeypatch.setattr(Config, "OPENAI_API_KEY", "test-key")
    monkeypatch.setattr(Config, "LANGCHAIN_API_KEY", None)
    
    with pytest.raises(ValueError, match="LANGCHAIN_API_KEY"):
        Config.validate()


def test_langsmith_default_values() -> None:
    """Testa valores padrão do LangSmith."""
    assert Config.LANGCHAIN_ENDPOINT == "https://api.smith.langchain.com"
    assert Config.LANGCHAIN_PROJECT == "memo-investment-platform"


def test_config_validation_with_keys(monkeypatch: pytest.MonkeyPatch) -> None:
    """Testa que validação passa quando chaves estão presentes."""
    monkeypatch.setattr(Config, "OPENAI_API_KEY", "test-openai-key")
    monkeypatch.setattr(Config, "LANGCHAIN_API_KEY", "test-langchain-key")
    
    # Não deve lançar exceção
    Config.validate()
