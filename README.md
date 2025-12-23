# Plataforma de Comunidade com API REST

API REST desenvolvida com FastAPI e SQLModel, simulando uma plataforma de comunidade com funcionalidades de postagens, categorias, tags, comentários, curtidas e busca.  
O projeto foi desenvolvido como prática de backend, com foco em organização de código, arquitetura em camadas, relacionamentos entre entidades e segurança básica via JWT.

---

## Tecnologias Utilizadas

- Python 3.10+
- FastAPI
- SQLModel
- SQLite
- Uvicorn
- JWT (python-jose)
- Passlib (bcrypt)

---

## Conceitos Aplicados

- Desenvolvimento de API REST
- CRUD completo
- Autenticação baseada em JWT
- Controle de acesso por roles (USER, MODERATOR, ADMIN)
- Relacionamento muitos-para-muitos (Post e Tag)
- Uso de tabela de associação (PostTag)
- Soft delete para comentários
- Paginação com limit e offset
- Busca textual
- Separação de responsabilidades (models, schemas e routers)
- Injeção de dependências com FastAPI
- Validação de dados com Pydantic

---

## Autenticação e Segurança

- Autenticação realizada por meio de tokens JWT
- Identificação do usuário obtida a partir do token (`sub`)
- Controle de permissões baseado em roles
- Endpoints sensíveis protegidos por dependências
- Informações críticas não são recebidas diretamente no body das requisições

Observação: o gerenciamento completo de usuários (registro e login) poderá ser expandido em etapas futuras do projeto.

---

## Funcionalidades Implementadas

### Posts
- Criação de postagens
- Listagem de postagens com paginação
- Atualização de postagens
- Exclusão de postagens
- Associação com categorias e tags

### Categorias e Tags
- CRUD de categorias
- Criação dinâmica de tags
- Relacionamento muitos-para-muitos entre posts e tags

### Comentários
- Criação de comentários
- Listagem de comentários por postagem
- Atualização de comentários
- Ocultação de comentários (soft delete)

### Curtidas
- Curtir postagens
- Curtir comentários
- Restrição de uma curtida por usuário

### Busca
- Busca de postagens por título ou conteúdo

---

## Como Executar o Projeto

### Criar ambiente virtual (opcional)

python -m venv venv  
source venv/bin/activate  

### Instalar dependências

pip install fastapi uvicorn sqlmodel python-jose passlib[bcrypt]  

### Executar a aplicação

uvicorn main:app --reload  

---

## Documentação Interativa

Após iniciar a aplicação, a documentação estará disponível em:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## Testes

- Os testes podem ser realizados diretamente pela interface do Swagger UI
- Endpoints protegidos exigem token JWT
- Tokens podem ser gerados manualmente para fins de teste

---

## Observações Importantes

- Banco de dados utilizado: SQLite
- As tabelas são criadas automaticamente na inicialização da aplicação
- Estrutura projetada para facilitar futuras expansões e manutenção

---

## Possíveis Evoluções Futuras

- Implementação completa de usuários (registro e login)
- Refresh token
- Contagem e agregação de curtidas
- Filtros avançados de busca
- Upload de imagens
- Testes automatizados
- Deploy em ambiente de produção

---

## Autoria

Projeto desenvolvido como prática acadêmica de Backend com API REST utilizando FastAPI e SQLModel.