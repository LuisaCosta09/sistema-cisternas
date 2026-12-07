# Sistema de Cisternas

Aplicação web Django para cadastrar e acompanhar cisternas, monitoramentos, alertas e abastecimentos, com controle de acesso por permissões e proteção dos registros por proprietário.

## Tecnologias

- Python 3.12, 3.13 ou 3.14 (requisito do Django 6.1).
- Django 6.1.4.
- SQLite, usando `db.sqlite3` na raiz.
- Templates Django, HTML, CSS e JavaScript.
- Bootstrap 5.3.3 (via CDN).

## Integrantes

- Luisa
- Pedro
- Ravany

## Diagrama de Classes

O diagrama está em [`Diagrama.png`](Diagrama.png).

## Como clonar

```bash
git clone https://github.com/LuisaCosta09/sistema-cisternas.git
cd sistema-cisternas
```

Depois, siga as seções **Configuração do ambiente** e **Banco de dados e execução** abaixo. Em Linux ou macOS, o ambiente virtual é criado com `python3 -m venv .venv` e ativado com `source .venv/bin/activate`.

## Como testar o sistema

1. Entre em `/entrar/` com o superusuário criado pelo `createsuperuser`. Ele serve para administrar e é um usuário do Django, por isso não aparece na lista de "Usuários" do sistema.
2. Em `/usuarios/novo/`, cadastre um usuário comum. Ele entra automaticamente no grupo **Operador**, que pode cadastrar cisternas, monitoramentos, alertas e abastecimentos.
3. Saia, entre com o usuário comum e cadastre uma cisterna. Esse usuário só enxerga os próprios registros.

## Créditos

A página inicial pública (landing page) foi adaptada do template gratuito **NovaPay (templatemo-623)**, de [TemplateMo](https://templatemo.com). Todo o restante da aplicação (models, views, formulários, URLs, permissões e templates internos) foi desenvolvido pelo grupo.

## Estrutura

- `config/`: configurações e URLs principais do projeto.
- `core/`: páginas e recursos compartilhados, permissões por proprietário e templates base.
- `usuarios/`: cadastro e perfil dos usuários, formulários e integração com o Django Admin.
- `cisternas/`: cadastro, listagem e detalhes de cisternas.
- `monitoramentos/`: registros de nível, consumo e situação.
- `alertas/`: registro e consulta de alertas.
- `abastecimentos/`: registros de reposição de água.
- `manage.py`: comandos de administração do Django.

Cada app de domínio contém seus models, views baseadas em funções (FBVs), formulários, URLs, migrations e templates.

## Requisitos

- Windows com PowerShell.
- Python 3.12, 3.13 ou 3.14.
- Acesso à internet para instalar o Django.

## Configuração do ambiente

Na pasta do projeto, crie e ative o ambiente virtual:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências declaradas pelo projeto:

```powershell
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` fixa a dependência direta Django em 6.1.4. O `pip` instala também as dependências transitivas necessárias.

## Banco de dados e execução

Aplique as migrations:

```powershell
python manage.py migrate
```

Crie uma conta administrativa interativamente, informando os dados solicitados no terminal:

```powershell
python manage.py createsuperuser
```

Inicie o servidor local:

```powershell
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/entrar/` para entrar no sistema. O Django Admin fica em `http://127.0.0.1:8000/admin/`. A página inicial pública está em `http://127.0.0.1:8000/`.

## Usuários e permissões

O projeto usa o mecanismo nativo de autenticação, grupos e permissões do Django. As permissões padrão `view`, `add`, `change` e `delete` são criadas para cada model ao executar `migrate`:

| Model | Visualizar | Cadastrar | Editar | Excluir |
| --- | --- | --- | --- | --- |
| `cisternas.cisterna` | `cisternas.view_cisterna` | `cisternas.add_cisterna` | `cisternas.change_cisterna` | `cisternas.delete_cisterna` |
| `monitoramentos.monitoramento` | `monitoramentos.view_monitoramento` | `monitoramentos.add_monitoramento` | `monitoramentos.change_monitoramento` | `monitoramentos.delete_monitoramento` |
| `alertas.alerta` | `alertas.view_alerta` | `alertas.add_alerta` | `alertas.change_alerta` | `alertas.delete_alerta` |
| `abastecimentos.abastecimento` | `abastecimentos.view_abastecimento` | `abastecimentos.add_abastecimento` | `abastecimentos.change_abastecimento` | `abastecimentos.delete_abastecimento` |
| `usuarios.usuario` | `usuarios.view_usuario` | `usuarios.add_usuario` | `usuarios.change_usuario` | `usuarios.delete_usuario` |

As páginas e operações exigem login e a permissão correspondente. Um visitante é encaminhado para o login; um usuário autenticado sem a permissão recebe HTTP 403. As listagens e operações também preservam o filtro por proprietário: usuários comuns veem e alteram somente os próprios registros; usuários `staff` podem acessar registros de outros proprietários nas operações para as quais tenham permissão. No comportamento nativo do Django, superusuários passam nas verificações de permissões.

O cadastro de outros usuários pela aplicação exige uma conta `staff` com `usuarios.add_usuario`. O formulário de perfil comum não permite modificar permissões, grupos ou privilégios da própria conta.

### Conceder ou remover permissões no Django Admin

1. Entre em `/admin/` com uma conta administrativa.
2. Abra **Usuários** e selecione o usuário, ou abra **Grupos** para configurar permissões para vários usuários.
3. No formulário de usuário, use **Permissões** para adicionar ou remover permissões individuais e grupos. Em um grupo, selecione as permissões desejadas e salve.
4. Para retirar acesso, remova a permissão individual ou o usuário do grupo correspondente e salve.

Para acessar o Django Admin, a conta precisa estar habilitada para o painel (`is_staff`); uma conta criada com `createsuperuser` já possui os privilégios de superusuário. Para criar usuários pela área de usuários do Django Admin, uma conta não superusuária precisa das permissões de adicionar e alterar usuários, além do acesso ao painel. A rota de cadastro de usuários da aplicação tem sua regra própria: exige `is_staff` e `usuarios.add_usuario`.

Permissões para alterar usuários são sensíveis: quem pode alterar usuários ou administrar suas permissões pode elevar privilégios, inclusive os próprios. Conceda esse acesso somente a superusuários ou administradores de confiança; não o atribua a usuários comuns que só precisam operar cisternas, monitoramentos, alertas ou abastecimentos.

## Testes

Com o ambiente virtual ativado, execute todos os testes Django com:

```powershell
python manage.py test --verbosity 2
```

O comando de verificação geral é:

```powershell
python manage.py check
```

Referências oficiais: [instalação do Django 6.1](https://docs.djangoproject.com/pt-br/6.1/topics/install/) e [autenticação, permissões e Django Admin](https://docs.djangoproject.com/pt-br/6.1/topics/auth/default/).
