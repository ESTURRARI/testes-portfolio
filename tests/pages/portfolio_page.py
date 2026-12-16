"""Page Object: concentra como encontrar os elementos do portfólio.

Se o HTML mudar, só este arquivo precisa ser atualizado, e os testes continuam iguais.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class PortfolioPage:
    NOME = (By.CSS_SELECTOR, "[data-testid='nome']")
    CARDS_PROJETO = (By.CSS_SELECTOR, "[data-testid='card-projeto']")
    CARDS_CASE = (By.CSS_SELECTOR, "[data-testid='card-case']")
    BOTAO_MENU = (By.CSS_SELECTOR, "[data-testid='botao-menu']")
    MENU = (By.CSS_SELECTOR, "[data-testid='menu']")
    LINK_EMAIL = (By.CSS_SELECTOR, "[data-testid='link-email']")
    LINK_GITHUB = (By.CSS_SELECTOR, "[data-testid='link-github']")

    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.espera = WebDriverWait(driver, 10)

    def abrir(self):
        self.driver.get(self.url)
        self.espera.until(EC.visibility_of_element_located(self.NOME))
        return self

    def nome(self):
        return self.driver.find_element(*self.NOME).text

    def secao(self, id_):
        return self.driver.find_element(By.CSS_SELECTOR, f"[data-testid='secao-{id_}']")

    def cards_projeto(self):
        return self.driver.find_elements(*self.CARDS_PROJETO)

    def cards_case(self):
        return self.driver.find_elements(*self.CARDS_CASE)

    def filtrar(self, categoria):
        seletor = (By.CSS_SELECTOR, f"[data-testid='filtro-{categoria}']")
        botao = self.driver.find_element(*seletor)
        # O site usa rolagem suave; "instant" evita clicar enquanto a página ainda está rolando
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", botao)
        self.espera.until(EC.element_to_be_clickable(seletor)).click()
        self.espera.until(lambda d: botao.get_attribute("aria-pressed") == "true")

    def clicar_link_menu(self, texto):
        self.driver.find_element(By.LINK_TEXT, texto).click()

    def menu_visivel(self):
        return self.driver.find_element(*self.MENU).is_displayed()

    def abrir_menu_mobile(self):
        self.driver.find_element(*self.BOTAO_MENU).click()
