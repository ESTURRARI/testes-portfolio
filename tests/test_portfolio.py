"""Testes de interface (end-to-end) do portfólio com Selenium."""
import pytest
from selenium.webdriver.support.ui import WebDriverWait

from tests.pages.portfolio_page import PortfolioPage


@pytest.fixture
def pagina(driver, url):
    return PortfolioPage(driver, url).abrir()


def test_titulo_da_aba(pagina, driver):
    assert "Gabriella Baldoni" in driver.title


def test_nome_aparece_no_topo(pagina):
    assert pagina.nome() == "Gabriella Baldoni"


@pytest.mark.parametrize("secao", ["sobre", "habilidades", "projetos", "cases", "contato"])
def test_todas_as_secoes_existem(pagina, secao):
    assert pagina.secao(secao).is_displayed()


def test_mostra_todos_os_projetos_por_padrao(pagina):
    assert len(pagina.cards_projeto()) >= 4


@pytest.mark.parametrize("categoria", ["Back-end", "Front-end", "Full-stack", "Testes"])
def test_filtro_mostra_so_a_categoria_escolhida(pagina, categoria):
    pagina.filtrar(categoria)
    cards = pagina.cards_projeto()
    assert cards, f"Nenhum projeto na categoria {categoria}"
    for card in cards:
        assert categoria.upper() in card.text.upper()


def test_filtro_todos_volta_a_mostrar_tudo(pagina):
    total = len(pagina.cards_projeto())
    pagina.filtrar("Testes")
    assert len(pagina.cards_projeto()) < total
    pagina.filtrar("Todos")
    assert len(pagina.cards_projeto()) == total


def test_estudos_de_caso_nao_tem_link_de_codigo(pagina):
    """Os projetos da Bosch são internos: não podem ter link 'Ver código'."""
    cases = pagina.cards_case()
    assert len(cases) == 3
    for case in cases:
        assert "Ver código" not in case.text


def test_menu_leva_para_a_secao(pagina, driver):
    pagina.clicar_link_menu("Contato")
    WebDriverWait(driver, 5).until(lambda d: d.current_url.endswith("#contato"))
    assert pagina.secao("contato").is_displayed()


def test_links_de_contato(pagina):
    email = pagina.driver.find_element(*PortfolioPage.LINK_EMAIL)
    github = pagina.driver.find_element(*PortfolioPage.LINK_GITHUB)
    assert email.get_attribute("href").startswith("mailto:")
    assert github.get_attribute("href") == "https://github.com/ESTURRARI"


def test_links_externos_abrem_em_nova_aba(pagina, driver):
    for link in driver.find_elements("css selector", "a[href^='http']"):
        assert link.get_attribute("target") == "_blank"
        assert "noreferrer" in (link.get_attribute("rel") or "")


def test_menu_mobile_abre_e_fecha(driver_celular, url):
    pagina = PortfolioPage(driver_celular, url).abrir()
    assert not pagina.menu_visivel()
    pagina.abrir_menu_mobile()
    assert pagina.menu_visivel()
    pagina.clicar_link_menu("Projetos")
    WebDriverWait(driver_celular, 5).until(lambda d: not pagina.menu_visivel())
