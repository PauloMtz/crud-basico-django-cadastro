# Cadastro com Django no Windows

Este repositório contém uma aplicação web em Python com Django para cadastro de clientes. Este guia mostra como preparar o ambiente no Windows, criar a estrutura do projeto, configurar o Django e executar migrações.

## 1. Pré-requisitos

Antes de começar, instale:

- Python 3.12 ou superior
- `pip` habilitado
- PowerShell ou Prompt de Comando
- VS Code opcional, mas recomendado

Para verificar a instalação no Windows:

```powershell
python --version
pip --version
```

Se o comando `python` não funcionar, tente:

```powershell
py --version
```

## 2. Criar a pasta do projeto

Exemplo:

```powershell
mkdir cadastro
cd cadastro
```

## 3. Criar e ativar o ambiente virtual

Crie um ambiente virtual para isolar as dependências do projeto:

```powershell
python -m venv .venv
```

Ative no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ative no Prompt de Comando:

```cmd
.venv\Scripts\activate.bat
```

Se o PowerShell bloquear a ativação, execute:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Depois ative o ambiente novamente.

## 4. Instalar o Django

Com o ambiente virtual ativo:

```powershell
pip install django
```

Para conferir a versão instalada:

```powershell
python -m django --version
```

## 5. Criar um projeto Django

Dentro da pasta desejada, crie o projeto:

```powershell
django-admin startproject cadastro .
```

Esse comando cria arquivos como:

- `manage.py`
- `cadastro/settings.py`
- `cadastro/urls.py`
- `cadastro/wsgi.py`

## 6. Criar uma aplicação Django

No Django, o projeto contém uma ou mais aplicações. Para criar a aplicação `clientes`:

```powershell
python manage.py startapp clientes
```

Isso gera arquivos como:

- `clientes/models.py`
- `clientes/views.py`
- `clientes/admin.py`
- `clientes/tests.py`

## 7. Registrar a aplicação nas configurações

Abra o arquivo `cadastro/settings.py` e adicione a app em `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'clientes',
]
```

Neste projeto, essa configuração já está feita.

## 8. Configurar o banco de dados

Por padrão, o Django usa SQLite, que é suficiente para desenvolvimento inicial.

Neste projeto, o banco está configurado em `cadastro/settings.py` assim:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.clientes',
    }
}
```

Se estiver criando um projeto novo, o Django normalmente usa `db.sqlite3`. Aqui o arquivo foi personalizado para `db.clientes`.

## 9. Criar os modelos

Os modelos representam as tabelas do banco. Exemplo simplificado deste projeto:

```python
from django.db import models

class Endereco(models.Model):
    cep = models.CharField(max_length=9)
    rua = models.CharField(max_length=100)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    endereco = models.OneToOneField(Endereco, on_delete=models.SET_NULL, null=True)
```

Depois de alterar ou criar modelos, é necessário gerar e aplicar migrações.

## 10. Criar a migração

O comando abaixo gera os arquivos de migração com base nas mudanças feitas em `models.py`:

```powershell
python manage.py makemigrations
```

Se quiser criar migração apenas para uma app específica:

```powershell
python manage.py makemigrations clientes
```

O Django criará arquivos em `clientes/migrations/`, por exemplo:

- `0001_initial.py`

## 11. Executar as migrações

Depois de gerar a migração, aplique as alterações no banco de dados:

```powershell
python manage.py migrate
```

Esse comando cria ou atualiza as tabelas do banco conforme os modelos e migrações pendentes.

## 12. Fluxo correto sempre que o modelo mudar

Sempre que você alterar `models.py`, siga esta ordem:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Resumo:

1. altera o modelo
2. executa `makemigrations`
3. executa `migrate`

## 13. Criar um superusuário

Para acessar o painel administrativo do Django:

```powershell
python manage.py createsuperuser
```

Informe usuário, e-mail e senha quando o terminal solicitar.

## 14. Executar o servidor de desenvolvimento

Com tudo configurado, inicie a aplicação:

```powershell
python manage.py runserver
```

Depois acesse no navegador:

```text
http://127.0.0.1:8000/
```

Painel administrativo:

```text
http://127.0.0.1:8000/admin/
```

## 15. Estrutura básica deste projeto

Estrutura principal usada neste repositório:

```text
cadastro/
|-- manage.py
|-- db.clientes
|-- cadastro/
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|   `-- asgi.py
`-- clientes/
    |-- models.py
    |-- views.py
    |-- forms.py
    |-- urls.py
    |-- templates/
    `-- migrations/
```

## 16. Comandos úteis no dia a dia

Ativar ambiente virtual no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar dependências:

```powershell
pip install django
```

Gerar migrações:

```powershell
python manage.py makemigrations
```

Aplicar migrações:

```powershell
python manage.py migrate
```

Rodar servidor:

```powershell
python manage.py runserver
```

Executar testes:

```powershell
python manage.py test
```

Verificar problemas de configuração:

```powershell
python manage.py check
```

## 17. Observações importantes

- Ative o ambiente virtual antes de usar `manage.py`.
- Sempre gere e aplique migrações depois de alterar modelos.
- Em desenvolvimento, SQLite simplifica a configuração inicial.
- Para produção, ajuste `DEBUG`, `ALLOWED_HOSTS`, banco de dados, arquivos estáticos e segredo da aplicação.

## 18. Exemplo de uso neste repositório

Se você já clonou este projeto, os passos mais comuns são:

```powershell
cd cadastro
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Com isso, a aplicação estará pronta para uso local no Windows.