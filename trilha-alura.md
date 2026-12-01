# trilha-alura.md — Mapa de Competências e Conexão com o `srs-project`

> **Sincronizado com:** `Checklist_Alura_Python` (Google Drive)  
> **Regra de Uso:** O agente deve usar este arquivo para calibrar o nível técnico das explicações e só avançar para tickets de fases superiores quando os pré-requisitos teóricos estiverem em andamento ou concluídos.

---

## 1. Domínio Consolidado (100% Concluído)
- **Pensamento Computacional e Lógica de Programação (100%)**
- **Python: Crie a sua primeira aplicação (100%)** — estruturas básicas, listas, dicionários, condicionais, funções e entrada/saída.

## 2. Foco Atual (Em Andamento)
- **Python: Aplicando a Orientação a Objetos (71% — Faltam 2 itens da Aula 04 + Aula 05):**
  - *Já domina:* Classes, atributos de instância vs. classe, `__init__`, `__str__`, `@property`, `@classmethod`, encapsulamento e composição.
  - *Aplicação direta no `srs-project`:* **Fase 1 (Tickets #1 e #2)** — encapsular corretamente a regra de negócio dentro dos métodos da classe `Card` em `models.py`.
- **Git e GitHub: Compartilhando e colaborando em projetos (18%):**
  - *Aplicação direta no `srs-project`:* Commits atômicos por ticket, leitura de `git diff` antes de commitar e manutenção de `.gitignore` (não versionar `srs_app.db` nem `venv/`).

## 3. Próxima Fila (Desbloqueia Fases 2, 3 e 4)
1. **Python: Avance na Orientação a Objetos e consuma API (0%):**
   - *Tópicos:* Herança, polimorfismo, `abc`, `venv`, `requirements.txt`, `requests`, JSON e introdução ao `FastAPI`.
   - *Desbloqueia:* **Tickets #3, #4 e #10**.
2. **Redes e Protocolos: Fundamentos da web (0%):**
   - *Tópicos:* HTTP, métodos (`GET`, `POST`, `PUT`, `DELETE`), headers, CORS, status codes (`200`, `201`, `204`, `404`, `422`).
   - *Desbloqueia:* Refinamento dos contratos RESTful e tratamento de erros entre `frontend/script.js` e `backend/main.py`.
3. **Python: Persistência de dados com arquivos, bancos de dados e APIs REST (0%):**
   - *Tópicos:* SQL, prevenção contra SQL Injection, `sqlite3`, `PostgreSQL`, `SQLAlchemy ORM`, `Pydantic` e CRUD REST completo.
   - *Desbloqueia:* **Fase 3 (Tickets #8 e #9)**.
4. **FastAPI e Python / Arquitetura / SOLID / Back-end com IA (0% — Médio Prazo):**
   - *Desbloqueia:* **Fase 4 (Tickets #11 e #12)** — integração limpa com API de LLM mantendo separação de camadas.