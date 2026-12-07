# Portal Comunitário — Associação dos Moradores e Comerciantes da Quadra 716 Norte (MVP)

Aplicação web mobile-first desenvolvida como Minimum Viable Product (MVP) para centralizar comunicados oficiais e permitir o registro e acompanhamento transparente de demandas comunitárias na **Quadra SHCGN 716 Norte (Asa Norte, Brasília-DF)**.

## Objetivos e Alinhamento
- **Público-alvo:** Moradores, comerciantes e diretoria da Associação dos Moradores e Comerciantes da Quadra 716 Norte (representada pela prefeita comunitária Cláudia Virgínia e pela vice-prefeita Emília Honorina Fernandes Ferreira).
- **ODS 11 (Cidades e Comunidades Sustentáveis):** Apoia a participação comunitária inclusiva (Meta 11.3) e o monitoramento colaborativo dos espaços públicos (Meta 11.7).
- **Acessibilidade (WCAG 2.1 AA):** Contraste mínimo de 4,5:1, áreas de toque >= 44x44px, rótulos persistentes e selos de status que combinam texto, ícone e cor.

## Funcionalidades do MVP
- **Tela 1 — Mural Público (RF01):** Exibe avisos fixados, alertas, agenda comunitária e contatos úteis sem necessidade de login.
- **Tela 2 — Registro Aberto de Demanda (RF02 / RNF02):** Permite registrar solicitações comunitárias sem cadastro prévio, gerando protocolo único (`716N-2026-XXX`) e ocultando publicamente o telefone opcional.
- **Tela 3 — Painel Público de Demandas (RF03 / RF05):** Lista as demandas registradas com filtros por categoria/status e respostas oficiais da gestão.

## Arquitetura e Tecnologias
- **Padrão:** MVT (Model-View-Template)
- **Backend:** Python 3.11+ e Flask
- **Banco de Dados:** SQLite com Flask-SQLAlchemy
- **Frontend:** HTML5 semântico, CSS3 responsivo mobile-first e Jinja2
- **Testes:** Pytest (unitários e de integração)

## Como rodar os testes
pytest -v
