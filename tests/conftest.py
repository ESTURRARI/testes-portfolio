import os

import pytest
from selenium import webdriver

URL_PADRAO = "https://esturrari.github.io/portfolio/"


@pytest.fixture(scope="session")
def url():
    """Endereço testado. Pode trocar com: PORTFOLIO_URL=http://localhost:5173/portfolio/ pytest"""
    return os.getenv("PORTFOLIO_URL", URL_PADRAO)


def criar_driver(largura, altura):
    opcoes = webdriver.ChromeOptions()
    opcoes.add_argument("--headless=new")
    opcoes.add_argument("--no-sandbox")
    opcoes.add_argument("--disable-dev-shm-usage")
    opcoes.add_argument(f"--window-size={largura},{altura}")
    return webdriver.Chrome(options=opcoes)


@pytest.fixture
def driver():
    d = criar_driver(1280, 900)
    yield d
    d.quit()


@pytest.fixture
def driver_celular():
    d = criar_driver(390, 844)
    yield d
    d.quit()
