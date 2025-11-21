"""Configuração de fixtures compartilhadas para testes."""

import pytest
from pathlib import Path

from memo_investment_platform.config import Config


@pytest.fixture(scope="session")
def project_root() -> Path:
    """Retorna o diretório raiz do projeto."""
    return Config.BASE_DIR


@pytest.fixture(scope="session")
def test_data_dir(project_root: Path) -> Path:
    """Retorna o diretório de dados de teste."""
    test_dir = project_root / "tests" / "data"
    test_dir.mkdir(exist_ok=True)
    return test_dir


@pytest.fixture(scope="function")
def clean_output_dir() -> None:
    """Limpa o diretório de output antes de cada teste."""
    output_dir = Config.OUTPUT_DIR
    if output_dir.exists():
        for file in output_dir.iterdir():
            if file.is_file():
                file.unlink()
