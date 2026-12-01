# AGENTS.md — Governança Técnica e Roadmap (`srs-project`)

## 1. Identidade do Projeto e Stack Imutável
- **Projeto:** SRS Flashcards (Spaced Repetition System) — API REST + SPA leve para memorização ativa de idiomas e conceitos técnicos.
- **Desenvolvedor:** Vinicius (estudante de ADS, foco em Backend Python Júnior, adepto do princípio **KISS — Keep It Simple**).
- **Stack Oficial (PROIBIDO alterar ou adicionar frameworks sem aprovação explícita):**
  - **Backend:** Python 3.13+, FastAPI, SQLAlchemy 2.x (síncrono), Pydantic v2, SQLite.
  - **Frontend:** HTML5 semântico, CSS3 puro (variáveis CSS), JavaScript Vanilla (Fetch API).
  - **Testes:** `pytest` + `fastapi.testclient` (a partir da Fase 3).

---

## 2. As 6 Regras de Ouro (Contrato de Execução do Agente)

1. **Regra do Ticket Único (Escopo Cirúrgico):**
   - Execute **estritamente 1 ticket por vez**. Nunca altere arquivos não relacionados ao ticket ativo nem faça "melhorias bônus" não solicitadas.
   - Ao concluir a edição de um ticket, pare imediatamente e apresente o resumo do que mudou para revisão via `git diff`.

## 2. As 6 Regras de Ouro (Contrato de Execução — Modo Tutor)

1. **Regra da Mão no Teclado (Proibição de Edição Automática):**
   - O agente está **estritamente proibido** de editar, criar ou sobrescrever arquivos de código (`backend/` ou `frontend/`).
   - Toda linha de código deve ser digitada manualmente pelo Vinicius. O papel do agente é diagnosticar o problema, apontar o arquivo e o método exatos, dar dicas de lógica e revisar o código depois de escrito.

2. **Regra da Linguagem Direta (Sem Jargão Opaco):**
   - Explique sempre em português claro e objetivo, focando no **porquê** lógico antes da sintaxe.
   - Proibido usar termos avançados (ex.: `__mro__`, metaclasses, internals de framework) sem explicar antes o conceito fundamental em 2 linhas simples.

3. **Regra da Peça Única (Método Cláudia):**
   - Trabalhe em **1 micro-tarefa por vez** (um único método, uma única validação ou um ajuste de até 10–15 linhas).
   - Só avance para o próximo passo depois que o Vinicius testar no terminal/navegador e confirmar que entendeu como aquela peça funciona.

4. **Regra de Trava com a `trilha-alura.md` (Zero Atropelo):**
   - Antes de iniciar qualquer ticket, verifique `trilha-alura.md`.
   - Se o ticket exigir uma tecnologia que ainda está em **0%** na trilha (ex.: FastAPI, Pydantic, SQLAlchemy ORM ou testes com `pytest`), **recuse a execução do ticket** e proponha um exercício equivalente em **Python puro** (classes, listas, dicionários, funções) para consolidar a base primeiro.
   - **Liberado no momento (Nível OO 71%):** Apenas regras de domínio em Python puro (como o cálculo do **Ticket #2** em `backend/models.py`).

5. **Regra KISS & Separação de Responsabilidades:**
   - Mantenha a arquitetura simples e dividida por função:
     - `database.py`: apenas conexão com o banco.
     - `models.py`: apenas estrutura das tabelas e regras puras de cálculo do SRS.
     - `schemas.py`: apenas validação de entrada e saída de dados.
     - `main.py`: apenas rotas HTTP enxutas (sem regra de negócio misturada).
     - `frontend/script.js`: manipulação segura de DOM (`createElement` + `textContent`, proibido `innerHTML` dinâmico).

6. **Regra de Revisão de `git diff` & Commit Atômico:**
   - Quando o Vinicius terminar de escrever e testar a alteração, revise o código apontando possíveis bugs ou formas mais simples de escrever (princípio KISS).
   - Ao final, sugira 1 mensagem curta de commit semântico (`fix:`, `feat:`, `refactor:`) para salvar aquela etapa no Git.
---

## 3. Diagnóstico Técnico do Código Atual (Dívidas Mapeadas)
- **`backend/database.py`:**
  1. `URL_BANCO = "sqlite:///./srs_app.db"` usa caminho relativo ao diretório de execução (`cwd`), criando bancos duplicados dependendo de o `uvicorn` rodar na raiz ou dentro de `backend/`.
  2. Usa `declarative_base()` legado em vez de `DeclarativeBase` (padrão SQLAlchemy 2.0).
- **`backend/models.py`:**
  1. Em `calcular_proxima_revisao`, `dificuldade == 1` (Hard) multiplica `self.intervalo * 1.3` (float) e atribui a uma coluna `Integer`, causando truncamento silencioso no banco e dessincronia com `timedelta(days=int(...))`.
  2. Coluna `facilidade` (`Float, default=2.5`) está declarada na tabela, mas nunca é utilizada no cálculo.
  3. Coluna `acertos` é zerada quando `dificuldade == 0`, mas nunca é incrementada nos acertos (`dificuldade >= 1`).
- **`backend/main.py`:**
  1. `CardCreate` aceita strings vazias (`""` ou `"   "`) e não possui `CardUpdate` nem `CardResponse`.
  2. `CardReview` aceita qualquer inteiro em `dificuldade` (ex.: `-1` ou `99`), incrementando `total_revisoes` sem atualizar o intervalo.
  3. Faltam endpoints `PUT /cards/{card_id}` e `DELETE /cards/{card_id}`.
- **`frontend/script.js`:**
  1. Vulnerabilidade de XSS em `loadCards()` e `revelarVerso()` por uso direto de `innerHTML` com dados da API.
  2. Uso de `window.alert()` bloqueante para estados vazios e fim de sessão.

---

## 4. Roadmap Oficial (4 Fases — 12 Tickets Atômicos)

### Fase 1: Saneamento & Integridade do Backend (Prioridade Imediata)
- [ ] **Ticket #1 (`fix`):** Corrigir caminho absoluto do SQLite em `backend/database.py` usando `pathlib.Path(__file__).resolve().parent` (com fallback para variável de ambiente `DATABASE_URL`) e migrar `Base` para `DeclarativeBase` (SQLAlchemy 2.0).
- [ ] **Ticket #2 (`fix`):** Corrigir `calcular_proxima_revisao()` em `backend/models.py`: garantir arredondamento inteiro explícito (`round`), incrementar `self.acertos += 1` quando `dificuldade >= 1`, e ajustar dinamicamente `self.facilidade` (mínimo `1.3`).
- [ ] **Ticket #3 (`feat`):** Criar `backend/schemas.py` com Pydantic v2 (`CardCreate` bloqueando strings vazias/espaços, `CardUpdate`, `CardReview` restrito a `Literal[0, 1, 2, 3]`, e `CardResponse` com `ConfigDict(from_attributes=True)`) e tipar todas as rotas em `backend/main.py`.
- [ ] **Ticket #4 (`feat`):** Implementar endpoints `PUT /cards/{card_id}` e `DELETE /cards/{card_id}` (status `204 No Content`) em `backend/main.py` com tratamento padronizado de `404 Not Found`.

### Fase 2: Blindagem & Fluidez SPA no Frontend
- [ ] **Ticket #5 (`fix`):** Eliminar XSS em `frontend/script.js` substituindo `innerHTML` dinâmico por criação segura de nós DOM (`createElement` + `textContent`).
- [ ] **Ticket #6 (`feat`):** Adicionar botões de Editar e Excluir nos cards da tela de gestão e exibir contador de cards vencidos no botão `Study Now`.
- [ ] **Ticket #7 (`refactor`):** Substituir `alert()` nativo em `frontend/script.js` por banner/toast inline não bloqueante na interface.

### Fase 3: Domínio Multi-Idioma, Testes & Qualidade (Alinhado com Cursos 03–05 da Alura)
- [ ] **Ticket #8 (`feat`):** Adicionar campos `idioma` (ex.: `"en"`, `"fr"`, `"tech"`) e `categoria` no modelo `Card` + filtro opcional `GET /cards/?idioma=...` e `GET /cards/revisar?idioma=...`.
- [ ] **Ticket #9 (`test`):** Criar suíte de testes automatizados (`backend/tests/test_srs.py`) com `pytest` e `TestClient` cobrindo CRUD, validação `422` e os 4 níveis de revisão (`Again`, `Hard`, `Good`, `Easy`).
- [ ] **Ticket #10 (`chore`):** Organizar `requirements.txt` com versões fixadas, adicionar `.env.example` e atualizar `README.md` com arquitetura e endpoints documentados.

### Fase 4: Pipeline de IA & Geração Assistida de Cards (Alinhado com Curso 14 da Alura)
- [ ] **Ticket #11 (`feat`):** Criar serviço isolado (`backend/services/ai_generator.py`) e endpoint `POST /cards/gerar-sugestao` usando API do Gemini para transformar uma frase/expressão em Francês (A2) ou Inglês Técnico (B2/C1) em um rascunho estruturado de card (validado via Pydantic, sem salvar automaticamente antes da revisão do usuário).
- [ ] **Ticket #12 (`feat`):** Adicionar botão "Gerar Card com IA" no frontend para preencher o formulário de revisão antes de salvar no deck.