# Fundação SpeedWagon – Controle de Despesas (Django)

## 10.1. Identificação

- **Nome do projeto:** Fundação SpeedWagon – Controle de Despesas
- **Integrante:** Nelson de Souza Araújo Neto
- **Disciplina:** Programação Web
- **Unidade:** II – Back-end com Django
- **Turma:** 6º período de Ciências da Computação
- **Tecnologias:** Python, Django, HTML, CSS, JavaScript e SQLite.

## 10.2. Descrição

O projeto Fundação SpeedWagon – Controle de Despesas tem como objetivo desenvolver uma aplicação web para auxiliar no gerenciamento e acompanhamento de despesas financeiras.

A aplicação permite registrar despesas, organizá-las por categorias e acompanhar sua situação por meio de diferentes status. Dessa forma, o usuário consegue consultar os registros, pesquisar despesas específicas e visualizar informações financeiras de maneira centralizada.

O sistema foi desenvolvido utilizando Python e Django, com persistência dos dados em banco SQLite.

Os principais modelos são:

- **Categoria:** representa a classificação das despesas.
- **Despesa:** representa cada registro financeiro e mantém um relacionamento com uma categoria.

Entre as regras de negócio implementadas estão a validação dos valores e das datas, o preenchimento automático da data de pagamento e a proteção contra operações que poderiam comprometer a integridade dos dados.

## 10.3. Modelos e relacionamentos

O projeto possui dois modelos principais:

### Categoria

Responsável por armazenar as categorias utilizadas na classificação das despesas.

Campos:

- `nome`: nome da categoria, com limite de 60 caracteres e valor único.

O método `__str__()` retorna o nome da categoria, facilitando sua identificação no sistema.

### Despesa

Responsável por armazenar os registros financeiros.

Campos:

- `descricao`: descrição da despesa, com limite de 120 caracteres.
- `valor`: valor financeiro, armazenado com duas casas decimais.
- `categoria`: relacionamento com o modelo Categoria.
- `forma_pagamento`: forma utilizada no pagamento.
- `status`: situação atual da despesa.
- `data`: data de registro da despesa.
- `data_pagamento`: data em que a despesa foi paga, podendo permanecer vazia.

O campo `status` possui três opções:

- Pendente;
- Paga;
- Cancelada.

O campo `forma_pagamento` possui quatro opções:

- Pix;
- Dinheiro;
- Cartão;
- Boleto.

### Relacionamento

O modelo Despesa possui uma chave estrangeira (`ForeignKey`) que estabelece um relacionamento com Categoria.

Foi utilizado `on_delete=models.PROTECT` para impedir que uma categoria seja excluída enquanto houver despesas vinculadas a ela. Essa decisão preserva a integridade dos registros financeiros.

Também foi utilizado `related_name="despesas"` para permitir acessar as despesas relacionadas a uma categoria.

## 10.4. Funcionalidades

A aplicação possui as seguintes funcionalidades implementadas:

- Cadastro de novas despesas.
- Listagem das despesas cadastradas.
- Visualização dos detalhes de cada despesa.
- Edição de despesas permitidas pelas regras do sistema.
- Exclusão de despesas permitidas pelas regras do sistema.
- Pesquisa de despesas pela descrição.
- Filtro por categoria.
- Filtro por status.
- Ordenação por data, da mais recente para a mais antiga ou da mais antiga para a mais recente.
- Ordenação por valor, do maior para o menor ou do menor para o maior.
- Dashboard financeiro com indicadores de valores e quantidades de despesas.
- Gráfico de distribuição dos valores por categoria.
- Exibição de mensagens de sucesso e erro nas operações.
- Preenchimento automático da data de pagamento quando uma despesa é marcada como paga.

## 10.5. Regras de negócio

As regras de negócio foram implementadas para garantir a consistência das informações e evitar operações inválidas.

**1. O valor da despesa deve ser maior que zero.**

Não são permitidos valores iguais ou inferiores a zero.

- **Local:** `despesas/forms.py`
- **Implementação:** método `clean_valor()`.

**2. A data da despesa não pode ser futura.**

O sistema verifica a data informada e rejeita registros cuja data seja posterior à data atual.

- **Local:** `despesas/forms.py`
- **Implementação:** método `clean_data()`.

**3. A data de pagamento é preenchida automaticamente.**

Quando uma despesa é marcada como paga, o sistema registra automaticamente a data atual, caso ainda não exista uma data de pagamento.

- **Local:** `despesas/forms.py`
- **Implementação:** método `save()` da classe `DespesaForm`.

**4. Despesas pagas ou canceladas não podem ser editadas.**

O sistema impede a abertura do formulário de edição para despesas que estejam nesses estados e apresenta uma mensagem ao usuário.

- **Local:** `despesas/views.py`
- **Implementação:** função `editar_despesa()`.

**5. Despesas pagas não podem ser excluídas.**

O sistema bloqueia a exclusão de despesas pagas e apresenta uma mensagem de erro.

- **Local:** `despesas/views.py`
- **Implementação:** função `excluir_despesa()`.

**6. Categorias com despesas vinculadas não podem ser excluídas.**

O relacionamento utiliza `on_delete=models.PROTECT`, impedindo a exclusão de categorias que possuam despesas relacionadas.

- **Local:** `despesas/models.py`
- **Implementação:** chave estrangeira do modelo `Despesa`.

## 10.6. Consultas ORM

As consultas ORM são utilizadas para recuperar, filtrar, ordenar e agregar informações diretamente no banco de dados.

As principais consultas estão localizadas em `despesas/views.py`.

| Consulta | Finalidade |
|---|---|
| `Despesa.objects.all()` | Recupera todas as despesas cadastradas. |
| `Despesa.objects.select_related("categoria")` | Recupera despesas juntamente com suas categorias relacionadas. |
| `Despesa.objects.filter(descricao__icontains=busca)` | Pesquisa despesas pela descrição, sem diferenciar letras maiúsculas e minúsculas. |
| `Despesa.objects.filter(categoria_id=categoria_id)` | Filtra despesas pela categoria selecionada. |
| `Despesa.objects.filter(status=status_selecionado)` | Filtra despesas pelo status. |
| `despesas.order_by("-data")` | Ordena despesas pela data, da mais recente para a mais antiga. |
| `despesas.order_by("data")` | Ordena despesas pela data, da mais antiga para a mais recente. |
| `despesas.order_by("-valor")` | Ordena despesas do maior para o menor valor. |
| `despesas.order_by("valor")` | Ordena despesas do menor para o maior valor. |
| `Despesa.objects.aggregate(total=Sum("valor"))` | Calcula o valor total das despesas. |
| `Despesa.objects.filter(status="paga").aggregate(total=Sum("valor"))` | Calcula o valor total das despesas pagas. |
| `Despesa.objects.filter(status="pendente").aggregate(total=Sum("valor"))` | Calcula o valor total das despesas pendentes. |
| `Despesa.objects.filter(status="cancelada").aggregate(total=Sum("valor"))` | Calcula o valor total das despesas canceladas. |
| `Despesa.objects.aggregate(quantidade=Count("id"))` | Conta a quantidade total de despesas cadastradas. |
| `Despesa.objects.filter(status="paga").count()` | Conta a quantidade de despesas pagas. |
| `Despesa.objects.filter(status="pendente").count()` | Conta a quantidade de despesas pendentes. |
| `Despesa.objects.filter(status="cancelada").count()` | Conta a quantidade de despesas canceladas. |
| `Despesa.objects.values("categoria__nome").annotate(total=Sum("valor"))` | Agrupa as despesas por categoria e calcula a soma dos valores de cada uma. |

## 10.7. Como executar

Para executar o projeto localmente, é necessário ter Python instalado.

**1. Clonar o repositório**

```bash
git clone https://github.com/Nelsonneto2006/Projeto-AV2---Desenvolvimento-Web.git
```

Entre na pasta do projeto:

```bash
cd Projeto-AV2---Desenvolvimento-Web
```

**2. Criar o ambiente virtual**

No Windows:

```powershell
python -m venv venv
```

**3. Ativar o ambiente virtual**

```powershell
.\venv\Scripts\Activate
```

**4. Instalar as dependências**

```powershell
pip install -r requirements.txt
```

**5. Aplicar as migrations**

```powershell
python manage.py migrate
```

As migrations são arquivos que registram as alterações realizadas na estrutura dos modelos. Quando um modelo é modificado, o comando `makemigrations` identifica as mudanças e gera uma nova migration. O comando `migrate` aplica essas alterações ao banco de dados.

Caso sejam realizadas alterações nos modelos, utilize:

```powershell
python manage.py makemigrations
python manage.py migrate
```

**6. Iniciar o servidor**

```powershell
python manage.py runserver
```

A aplicação estará disponível no endereço:

http://127.0.0.1:8000/

## 10.8. Como popular

O projeto possui um comando personalizado para inserir dados fictícios no banco de dados.

Para executar a população:

```powershell
python manage.py popular
```

O comando cria dados de demonstração para permitir a utilização das funcionalidades de listagem, pesquisa, filtros, ordenação e dashboard.

A base de demonstração foi preparada com 6 categorias e 17 despesas fictícias.

Os dados são armazenados no SQLite e permanecem disponíveis após a reinicialização do servidor.

## 10.9. Estrutura do projeto

Estrutura principal do projeto:

```text
AV2/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── despesas/
│   ├── migrations/
│   ├── management/
│   │   └── commands/
│   │       └── popular.py
│   ├── templates/
│   │   └── despesas/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── detalhes.html
│   │       ├── listar.html
│   │       └── formulario.html
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
└── css/
    └── style.css
```

**Principais diretórios e arquivos:**

- `config/`: configurações gerais do projeto Django.
- `despesas/`: aplicação responsável pelas funcionalidades de controle de despesas.
- `models.py`: definição dos modelos e relacionamentos.
- `forms.py`: formulários e validações dos dados.
- `views.py`: regras de processamento, consultas ORM e respostas às requisições.
- `urls.py`: definição das rotas da aplicação.
- `templates/`: páginas HTML renderizadas pelo Django.
- `css/`: arquivos responsáveis pela apresentação visual.
- `migrations/`: histórico das alterações na estrutura do banco de dados.
- `tests.py`: testes automatizados das regras de negócio.
- `requirements.txt`: dependências necessárias para executar o projeto.

## 10.10. Histórico e participação

O desenvolvimento foi realizado por etapas, utilizando Git e GitHub para controlar as alterações no código.

As principais etapas foram:

1. Criação e configuração do projeto Django.
2. Implementação dos modelos e relacionamentos.
3. Desenvolvimento dos formulários e validações.
4. Implementação das operações de cadastro, listagem, edição e exclusão.
5. Desenvolvimento das consultas, filtros e ordenações.
6. Criação do dashboard financeiro e do gráfico por categoria.
7. Implementação e verificação das regras de negócio.
8. Criação dos testes automatizados.
9. Preparação da documentação do projeto.

Foram utilizadas branches para organizar o desenvolvimento:

- `feature/models`: implementação inicial dos modelos e estrutura do banco de dados.
- `feature/crud`: desenvolvimento e finalização das funcionalidades, consultas, dashboard e testes.
- `main`: branch principal, que recebeu a integração das alterações desenvolvidas.

**Participação:** O projeto foi desenvolvido individualmente por Nelson de Souza Araújo Neto, desde a configuração inicial do ambiente até a implementação das funcionalidades, testes e documentação.

## 10.11. Decisões técnicas

Durante o desenvolvimento, foram tomadas decisões para melhorar a organização, a segurança e a integridade dos dados.

**1. Utilização de `on_delete=models.PROTECT`**

Foi escolhido `PROTECT` no relacionamento entre Despesa e Categoria para impedir que uma categoria utilizada por despesas seja excluída acidentalmente.

**2. Utilização de ModelForm**

O `ModelForm` foi escolhido para relacionar os campos do formulário diretamente ao modelo `Despesa`, facilitando a validação e o armazenamento dos dados.

**3. Validações personalizadas no formulário**

As validações de valor e data foram implementadas em `forms.py`, utilizando os métodos `clean_valor()` e `clean_data()`. Dessa maneira, os dados são verificados no servidor antes de serem armazenados.

**4. Utilização de `select_related()`**

Foi utilizado `select_related("categoria")` na listagem para recuperar os dados da categoria junto com as despesas, evitando consultas adicionais desnecessárias ao banco.

**5. Utilização de agregações ORM no dashboard**

Foram utilizadas funções como `Sum()` e `Count()` para calcular indicadores financeiros diretamente no banco de dados, evitando valores fixos no template.

**6. Separação entre templates e CSS**

Os arquivos HTML foram organizados em templates do Django, enquanto a apresentação visual foi mantida em um arquivo CSS estático. Isso facilita a manutenção e a organização do código.

## 10.12. Limitações

O projeto atende às funcionalidades principais de controle de despesas, mas existem melhorias que poderiam ser implementadas futuramente:

- Implementação de autenticação e login de usuários.
- Controle de permissões de acesso.
- Desenvolvimento de uma API para integração com outros sistemas.
- Ampliação dos relatórios financeiros.
- Implementação de funcionalidades adicionais para gerenciamento de categorias.
- Melhorias na interface e na experiência de utilização.

Essas melhorias podem ampliar as possibilidades de utilização da aplicação em um cenário real.

## 10.13. Uso de IA

Ferramentas de inteligência artificial foram utilizadas como apoio durante o desenvolvimento do projeto, principalmente para esclarecer dúvidas, compreender conceitos do Django, revisar trechos de código, identificar possíveis erros e orientar a criação de testes.

O código foi analisado e testado durante o desenvolvimento. As decisões finais e a responsabilidade pelo funcionamento do projeto permanecem com o desenvolvedor.

| Data | Modelo de IA | Resumo do prompt utilizado | Onde foi usado |
|---|---|---|---|
| 09/12/2026 | ChatGPT – GPT-6 | Solicitação de análise e explicação de trechos do projeto Django. | `views.py`, `forms.py` e templates. |
| 10/12/2026 | ChatGPT – GPT-6 | Orientação para implementar e verificar o preenchimento automático da data de pagamento. | `forms.py`. |
| 10/12/2026 | ChatGPT – GPT-6 | Orientação para testar as regras de negócio e criar testes automatizados. | `tests.py`. |
| 10/12/2026 | ChatGPT – GPT-6 | Revisão de consultas ORM, validações e organização da documentação. | `views.py`, `models.py` e `README.md`. |

As sugestões fornecidas pela ferramenta foram analisadas e verificadas por meio da execução do projeto e dos testes automatizados. A ferramenta foi utilizada como apoio ao aprendizado e à resolução de dúvidas, não como substituta da compreensão do código.