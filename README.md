# VELOX Motors — Backend API

> API REST profissional para stand automóvel de luxo em Lisboa, Portugal.

## 🚗 Sobre o Projecto

O VELOX Motors é um website cinematográfico de stand automóvel de luxo.
Este repositório contém o backend — uma API REST construída com Django e Django REST Framework.

## 🛠️ Tecnologias

- **Python 3.14** + **Django 6**
- **Django REST Framework** — API REST
- **JWT** — Autenticação segura
- **drf-spectacular** — Documentação Swagger
- **django-axes** — Protecção anti força bruta
- **django-filter** — Filtros avançados
- **Pillow** — Gestão de imagens
- **SQLite** (desenvolvimento) / **PostgreSQL** (produção)

## 🔒 Segurança

- JWT com blacklist e refresh rotation
- Protecção anti força bruta (django-axes)
- CORS configurado
- Rate limiting
- Security headers (XSS, CSRF, Clickjacking)
- Variáveis de ambiente (.env)

## 📡 Endpoints da API

### Carros

GET  /api/cars/              → listar carros
GET  /api/cars/{slug}/       → detalhe do carro
GET  /api/cars/featured/     → carros em destaque

### Marcas

GET  /api/brands/            → listar marcas
GET  /api/brands/{slug}/     → detalhe da marca

### Categorias

GET  /api/categories/        → listar categorias
GET  /api/categories/{slug}/ → detalhe da categoria

### Contactos

POST /api/contacts/          → enviar contacto

### Testemunhos

GET  /api/testimonials/      → listar testemunhos
POST /api/testimonials/      → enviar testemunho

### Autenticação

POST /api/auth/login/        → obter token JWT
POST /api/auth/refresh/      → renovar token

### Documentação

GET  /swagger/               → Swagger UI
GET  /redoc/                 → ReDoc

## ⚙️ Instalação

### 1. Clonar o repositório
```bash
git clone https://github.com/paulino-domingos/velox-motors-backend.git
cd velox-motors-backend
```

### 2. Criar ambiente virtual
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente
```bash
# Criar ficheiro .env
cp .env.example .env
# Editar .env com as tuas configurações
```

### 5. Correr migrations
```bash
python manage.py migrate
```

### 6. Criar superuser
```bash
python manage.py createsuperuser
```

### 7. Correr servidor
```bash
python manage.py runserver
```

### 8. Abrir Swagger

http://127.0.0.1:8000/swagger/

## 📁 Estrutura do Projecto

backend/
├── cars/           → modelos, API de carros, marcas e categorias
├── contacts/       → pedidos de contacto
├── testimonials/   → testemunhos de clientes
├── core/           → configurações e URLs principais
├── .env            → variáveis de ambiente (não vai ao GitHub!)
├── requirements.txt
└── manage.py

## 👤 Autor

**Paulino Domingos**
- GitHub: [@paulino-domingos](https://github.com/paulino-domingos)
- LinkedIn: [Paulino Domingos](https://linkedin.com/in/paulino-domingos-aa110532b)
- Email: paulino12616@gmail.com
- Stack: Python · Django · DRF · React · SQL