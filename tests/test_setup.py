"""Testes para o módulo de configuração."""

import pytest
from pathlib import Path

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
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    
    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        Config.validate()


def test_langsmith_default_values() -> None:
    """Testa valores padrão do LangSmith."""
    assert Config.LANGCHAIN_ENDPOINT == "https://api.smith.langchain.com"
    assert Config.LANGCHAIN_PROJECT == "memo-investment-platform"
