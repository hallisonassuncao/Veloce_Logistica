# 🚚 Veloce Logística Inteligente

### Sistema de Monitoramento de Frotas e Manutenção Preditiva

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![REST API](https://img.shields.io/badge/REST-API-009688?style=for-the-badge)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger-OpenAPI_3.0-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)
![Status](https://img.shields.io/badge/Status-Protótipo-orange?style=for-the-badge)

## 📋 Sobre o projeto

O **Veloce Logística Inteligente** é uma aplicação web Full Stack desenvolvida para o monitoramento operacional de frotas, registro de telemetria veicular, análise preditiva de falhas mecânicas, abertura automática de Ordens de Serviço (OS) e disparo de alertas via WhatsApp.

A plataforma utiliza uma arquitetura baseada em Python, Django, Django REST Framework (DRF), `drf-spectacular` (Swagger/OpenAPI) e SQLite (com suporte pronto para PostgreSQL), integrando um dashboard operacional moderno em modo escuro com efeito *glassmorphism* e gráficos interativos.

O projeto busca demonstrar como a integração entre telemetria, regras de priorização e automações de alerta pode aumentar a disponibilidade da frota, reduzir paradas inesperadas e apoiar a tomada de decisões operacionais.

> [!IMPORTANT]
> O sistema possui caráter demonstrativo e está configurado para execução em ambiente de desenvolvimento local. A utilização em produção depende de avaliações técnicas, operacionais e de segurança.

---

## 🎯 Objetivos

- Centralizar o cadastro de motoristas, veículos e registros de telemetria da frota.
- Disponibilizar um dashboard operacional em tempo real com indicadores de manutenção.
- Processar dados de telemetria (temperatura do motor, consumo médio, quilometragem e código OBD) por meio de um motor preditivo.
- Classificar automaticamente o risco de falha em `CRITICO`, `MODERADO` ou `PREVENTIVO`.
- Gerar Ordens de Serviço (OS) automaticamente para eventos críticos e moderados.
- Simular e suportar o envio de alertas críticos via WhatsApp API.
- Disponibilizar uma API REST documentada com Swagger / OpenAPI 3.0.
- Garantir resiliência por meio de *fallback* determinístico local quando APIs externas não estiverem configuradas ou disponíveis.
- Aplicar boas práticas de desenvolvimento Full Stack.

---

## 🚀 Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 📊 Dashboard operacional | Painel moderno (*Dark Mode* + *Glassmorphism*) com KPIs e sidebar de navegação |
| 🚛 Gestão de veículos | Cadastro e listagem de veículos com associação a motoristas |
| 👥 Gestão de motoristas | Cadastro de motoristas com CNH e número de WhatsApp |
| 📡 Registro de telemetria | Coleta de temperatura do motor, consumo médio, código OBD e quilometragem |
| ⚙️ Motor preditivo | Análise automática de risco com integração externa ou *fallback* local |
| 🛠️ Ordens de Serviço (OS) | Abertura automática para riscos críticos/moderados e conclusão em 1 clique |
| 💬 Alertas WhatsApp | Integração HTTP com WhatsApp API e modo de simulação em log |
| 📈 Gráfico interativo | Distribuição de predições por prioridade com Chart.js |
| 📖 Swagger / OpenAPI | Documentação interativa da API REST via `drf-spectacular` |
| 🗃️ Administração | Gerenciamento completo de registros pelo Django Admin |
| 🗄️ Banco de dados | Persistência com SQLite e script SQL pronto para PostgreSQL |

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do backend |
| Django 5 | Framework de desenvolvimento web |
| Django REST Framework | Desenvolvimento da API REST |
| `drf-spectacular` | Geração de esquema OpenAPI 3.0 e interface Swagger |
| `requests` | Comunicação HTTP com motor preditivo externo e WhatsApp API |
| `python-dotenv` | Carregamento de variáveis de ambiente via `.env` |
| Django ORM | Gerenciamento e persistência dos dados |
| Django Admin | Administração de registros e usuários |
| SQLite / PostgreSQL | Banco de dados relacional (SQLite local / script PostgreSQL incluso) |
| Tailwind CSS | Estilização moderna com *glassmorphism* |
| Chart.js | Visualização gráfica de predições |
| Lucide Icons | Ícones vetoriais do dashboard |
| PowerShell | Configuração e execução do ambiente Windows |
| Git / GitHub | Controle de versão e hospedagem do código-fonte |
| Visual Studio Code | Ambiente de desenvolvimento |

---

## 📂 Estrutura do projeto

```text
Projeto_Veloce_Logistica_FullStack/
├── api/
│   ├── contrato_api_exemplo.json   # Exemplo de payload request/response do motor preditivo
│   └── schema_inicial.sql          # Modelagem relacional inicial em PostgreSQL
├── config/
│   ├── settings.py                 # Configurações do Django, DRF, Swagger e .env
│   ├── urls.py                     # Rotas principais (Dashboard, Admin, API e Swagger)
│   └── wsgi.py                     # Ponto de entrada WSGI
├── docs/
│   └── planejamento_sprints.md     # Planejamento de 12 semanas (6 sprints)
├── frota/
│   ├── migrations/                 # Migrações do banco de dados
│   ├── services/
│   │   ├── motor_preditivo.py      # Integração HTTP externa + fallback determinístico
│   │   └── whatsapp.py             # Integração WhatsApp API + simulação em log
│   ├── templates/frota/
│   │   └── dashboard.html          # Painel operacional (Tailwind + Chart.js + Lucide)
│   ├── admin.py                    # Registro dos modelos no Django Admin
│   ├── apps.py
│   ├── models.py                   # Motorista, Veiculo, Telemetria, PredicaoManutencao, OrdemServico
│   ├── serializers.py              # Serializers REST
│   ├── tests.py                    # Testes automatizados do fluxo preditivo e dashboard
│   ├── urls.py                     # Rotas da API v1
│   └── views.py                    # ViewSets, resumo do dashboard e ação de análise
├── .env.example                    # Modelo de variáveis de ambiente
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

O ambiente virtual `venv` e o banco de dados local `db.sqlite3` são criados durante a configuração do projeto e estão ignorados pelo `.gitignore`.

---

## ⚙️ Pré-requisitos

Antes de executar o projeto, instale:

- Python 3.11+ compatível com as dependências.
- Windows PowerShell.
- Git (opcional).
- Visual Studio Code (recomendado).
- Navegador web atualizado.

---

## 💻 Instalação e execução

### 1. Configurar o ambiente virtual — Windows

Abra o terminal do Visual Studio Code na raiz do projeto.

Crie o ambiente virtual:

```powershell
python -m venv venv
```

Ative o ambiente virtual:

```powershell
venv\Scripts\activate
```

### 2. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 3. Gerar as migrações

```powershell
python manage.py makemigrations frota
```

### 4. Configurar o banco de dados

```powershell
python manage.py migrate
```

### 5. Executar os testes automatizados

```powershell
python manage.py test frota
```

### 6. Criar o usuário administrador (opcional)

```powershell
python manage.py createsuperuser
```

Informe o nome de usuário, e-mail e senha solicitados pelo Django.

### 7. Iniciar o servidor

```powershell
python manage.py runserver
```

Sistema disponível em:

http://127.0.0.1:8000/

---

## 🖥️ Ambiente de execução

| Serviço | Endereço |
|---|---|
| Dashboard Web | http://127.0.0.1:8000/ |
| Swagger API Docs | http://127.0.0.1:8000/api/docs/ |
| Esquema OpenAPI | http://127.0.0.1:8000/api/schema/ |
| API REST (v1) | http://127.0.0.1:8000/api/v1/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

> [!NOTE]
> Os endereços estão disponíveis somente enquanto o servidor local estiver em execução.

---

## 🏗️ Arquitetura do sistema

```mermaid
flowchart LR
    A[Usuário / Operador] --> B[Dashboard Web]
    B --> C[API REST - DRF]
    C --> D[Backend Django]

    D --> E[Gestão de Frota]
    D --> F[Registro de Telemetria]
    D --> G[Motor Preditivo]
    D --> H[Ordens de Serviço]
    D --> I[Notificação WhatsApp]

    G --> J[API Externa ou Fallback Local]
    I --> K[WhatsApp API ou Log Local]

    D --> L[Django ORM]
    L --> M[(SQLite / PostgreSQL)]

    N[Administrador] --> O[Django Admin]
    O --> L
```

A arquitetura separa claramente a interface operacional, a camada de API REST, os serviços de integração resilientes e a persistência relacional.

---

## 📊 Dashboard operacional

O dashboard disponibiliza o acompanhamento completo da frota em uma interface moderna e responsiva.

### Recursos

- Cards de KPI com atualização em tempo real (veículos, ativos em rota, motoristas, alertas críticos e OS abertas).
- Gráfico de barras com distribuição de predições por prioridade (**Crítico**, **Moderado** e **Preventivo**).
- Formulários em abas para cadastro de **Motorista**, **Veículo** e envio/análise de **Telemetria**.
- Tabela de **Ordens de Serviço Recentes** com botão para concluir a OS em 1 clique.
- Tabela de **Últimas Telemetrias** com destaque visual em vermelho para temperaturas críticas (`≥ 100 °C`) e botão de reanálise.
- Notificações *toast* para confirmação de ações e erros.

### Fluxo conceitual

```mermaid
flowchart LR
    A[(SQLite)] --> B[API /api/v1/dashboard/resumo/]
    B --> C[Dashboard HTML + JS]
    C --> D[Cards KPI]
    C --> E[Gráfico Chart.js]
    C --> F[Tabelas Dinâmicas]
    C --> G[Formulários de Cadastro]
```

---

## 📈 Motor preditivo e regras de classificação

Ao acionar o endpoint `POST /api/v1/telemetrias/{id}/analisar/`, o serviço `consultar_motor_preditivo` tenta enviar os dados para a URL configurada em `PREDICTIVE_ENGINE_URL`. Caso não haja URL configurada ou ocorra falha de rede/timeout, o sistema executa o **fallback determinístico local**.

### Regras do fallback local

| Condição | Componente de risco | Probabilidade | Prioridade | Prazo estimado | Notifica WhatsApp? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Temperatura `≥ 100 °C` ou OBD `P02*` | `motor` | 87,4% | `CRITICO` | 3 dias | Sim |
| Temperatura `≥ 92 °C` ou qualquer código OBD | `sistema_mecanico` | 58,0% | `MODERADO` | 10 dias | Não |
| Parâmetros normais | `geral` | 12,5% | `PREVENTIVO` | 45 dias | Não |

### Fluxo de processamento

```mermaid
flowchart TD
    A[Telemetria Registrada] --> B[POST /analisar/]
    B --> C{API Externa Configurada?}
    C -->|Sim| D[Requisição HTTP com Timeout 5s]
    D -->|Falha de Rede| E[Fallback Determinístico Local]
    C -->|Não| E
    D -->|Sucesso| F[Salva PredicaoManutencao]
    E --> F
    F --> G{Prioridade CRÍTICO ou MODERADO?}
    G -->|Sim| H[Cria Ordem de Serviço]
    H --> I{Notificar WhatsApp?}
    I -->|Sim| J[Envia Alerta / Registra Log]
    G -->|Não| K[Apenas Histórico Preventivo]
```

> [!IMPORTANT]
> No modo local (*fallback*), a classificação é baseada em regras determinísticas. Para uso com modelos de Machine Learning, basta informar a URL e o token do motor preditivo externo no arquivo `.env`.

---

## 🗄️ Banco de dados

O projeto utiliza SQLite integrado ao ORM do Django para desenvolvimento local e disponibiliza o script `api/schema_inicial.sql` para criação das tabelas em **PostgreSQL**.

### Entidades principais

- `Motorista` (nome, CNH única, telefone WhatsApp, ativo)
- `Veiculo` (placa única, modelo, ano, quilometragem atual, status, motorista)
- `Telemetria` (veículo, temperatura do motor, consumo médio, código OBD, quilometragem)
- `PredicaoManutencao` (veículo, telemetria, componente de risco, probabilidade, prioridade, prazo, recomendação, payload JSON)
- `OrdemServico` (veículo, predição, descrição, prioridade, status, flag de notificação WhatsApp)

---

## 📡 API REST

O sistema disponibiliza uma API REST completa desenvolvida com Django REST Framework e documentada com Swagger / OpenAPI 3.0.

### Principais endpoints (`/api/v1/`)

| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/api/v1/dashboard/resumo/` | Retorna métricas agregadas para KPIs e gráfico |
| `GET` / `POST` | `/api/v1/motoristas/` | Lista ou cadastra motoristas |
| `GET` / `POST` | `/api/v1/veiculos/` | Lista ou cadastra veículos da frota |
| `GET` / `POST` | `/api/v1/telemetrias/` | Lista ou registra leituras de telemetria |
| `POST` | `/api/v1/telemetrias/{id}/analisar/` | Executa análise preditiva, gera OS e dispara alerta |
| `GET` | `/api/v1/predicoes/` | Consulta o histórico de predições |
| `GET` / `POST` | `/api/v1/ordens-servico/` | Lista ou cria ordens de serviço |
| `PATCH` | `/api/v1/ordens-servico/{id}/status/` | Atualiza o status da OS (`ABERTA`, `EM_ANDAMENTO`, `CONCLUIDA`) |

---

## ⚙️ Variáveis de ambiente (`.env`)

Configure as variáveis abaixo com base no arquivo `.env.example`:

```env
DEBUG=True
SECRET_KEY=sua-chave-secreta-django-aqui
USE_POSTGRES=False

# PostgreSQL (usado apenas se USE_POSTGRES=True)
DB_NAME=veloce_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Motor Preditivo Externo (deixe vazio para fallback local)
PREDICTIVE_ENGINE_URL=
PREDICTIVE_ENGINE_TOKEN=

# WhatsApp API (deixe vazio para simulação em log)
WHATSAPP_API_URL=
WHATSAPP_API_TOKEN=
```

---

## 🧪 Verificação e testes

Para validar as configurações do Django:

```powershell
python manage.py check
```

Para executar os testes automatizados da aplicação `frota`:

```powershell
python manage.py test frota
```

Os testes cobrem o fluxo crítico de análise preditiva (criação da predição, abertura automática de OS e notificação WhatsApp) e o endpoint de resumo do dashboard.

---

## 🔧 Solução de problemas

| Problema | Solução |
|---|---|
| `ModuleNotFoundError: No module named 'django'` | Ative o `venv` e conclua o `pip install -r requirements.txt` |
| Erro de build com `psycopg2-binary` | Mantenha-o comentado no `requirements.txt` ao usar SQLite local |
| Erro de DNS (`getaddrinfo failed`) em API externa | Deixe `PREDICTIVE_ENGINE_URL` e `WHATSAPP_API_URL` vazias no `.env` |
| Página raiz abrindo o Swagger antigo | Certifique-se de rodar a pasta `FullStack` e pressione `Ctrl + F5` no navegador |
| Porta 8000 ocupada | Execute `python manage.py runserver 8001` |

---

## 📊 Escopo do projeto

| Componente | Situação |
|---|---|
| Sistema Web Django | Implementado |
| Dashboard operacional (Dark Mode / Glassmorphism) | Implementado |
| Gráfico interativo (Chart.js) | Implementado |
| API REST completa (`/api/v1/`) | Implementado |
| Documentação Swagger / OpenAPI 3.0 | Implementado |
| SQLite local | Implementado |
| Script SQL para PostgreSQL | Implementado |
| Motor preditivo (HTTP externo + fallback local) | Implementado |
| Abertura automática e atualização de OS | Implementado |
| Alertas WhatsApp (HTTP externo + simulação em log) | Implementado |
| Testes automatizados (`frota/tests.py`) | Implementado |
| Autenticação JWT na API | Melhoria futura |
| Modelo de Machine Learning em produção | Melhoria futura |
| Exportação de relatórios PDF/CSV | Melhoria futura |

---

## 📈 Melhorias futuras

- Autenticação e autorização por perfil (JWT / Session) na API REST e no dashboard.
- Treinamento e hospedagem de modelo real de Machine Learning para predição de falhas.
- Histórico detalhado de manutenção por veículo e geração de relatórios em PDF e CSV.
- Containerização com Docker e pipeline CI/CD no GitHub Actions.
- Implantação em produção com PostgreSQL, Gunicorn e HTTPS.

---

## 👨‍💻 Desenvolvedor

<h3 align="center">Hallison Assunção</h3>
<p align="center">Desenvolvedor Full Stack | Python | Django | JavaScript</p>
<p align="center"><a href="https://github.com/hallisonassuncao"><img src="https://img.shields.io/badge/GITHUB-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"></a></p>

---

<h3 align="center">🚚 VELOCE LOGÍSTICA INTELIGENTE</h3>
<p align="center"><strong>Sua gestão de frotas sob controle.</strong></p>
<p align="center"><small>Copyright © 2026 Hallison Assunção</small></p>
<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:087F98,45:1646A8,100:101A3B&height=115&section=footer" width="100%" alt="Rodapé azul ondulado VELOCE"></p>
