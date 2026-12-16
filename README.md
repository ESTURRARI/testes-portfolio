# Testes do Portfólio

![Testes](https://github.com/ESTURRARI/testes-portfolio/actions/workflows/testes.yml/badge.svg)

Testes automatizados de interface (end-to-end) do meu [portfólio](https://esturrari.github.io/portfolio/), feitos com **Selenium** e **Pytest**.

Eles rodam sozinhos no **GitHub Actions** a cada atualização e também uma vez por dia, para garantir que o site no ar continua funcionando. No final, é gerado um relatório em HTML.

## O que é testado

| Teste | O que garante |
|---|---|
| Título e nome | A página carrega com o título e o nome certos |
| Seções | Sobre, Habilidades, Projetos, Estudos de caso e Contato aparecem |
| Filtro de projetos | Cada filtro mostra só os projetos daquela categoria, e "Todos" volta a mostrar tudo |
| Estudos de caso | Os projetos internos não têm link de código (regra de confidencialidade) |
| Navegação | O menu leva para a seção certa |
| Contato | Links de e-mail e GitHub estão corretos |
| Segurança | Links externos abrem em nova aba com `rel="noreferrer"` |
| Responsivo | No celular, o menu abre e fecha corretamente |

## Boas práticas usadas

- **Page Object Model**: os seletores ficam em `tests/pages/portfolio_page.py`. Se o site mudar, só esse arquivo é atualizado.
- **Seletores `data-testid`**: não quebram quando o visual muda.
- **Esperas explícitas** (`WebDriverWait`) em vez de `sleep`.
- **Testes parametrizados**: um teste roda para várias seções e categorias.

## Como rodar

```bash
pip install -r requirements.txt
pytest -v
```

Para testar o site rodando na sua máquina:

```bash
PORTFOLIO_URL=http://localhost:5173/portfolio/ pytest -v
```
