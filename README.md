## PROJETO SITE FITLOG

Projeto simples de uma página html feita em Python e Django
com class-based-views, utilizando o banco de dados PostgresSQL.

### Criação de um diretório com o nome do projeto (fusion) num ambiente virtual

### Instalação do django e outras aplicações (bibliotecas) que pecisa para o projeto

### Criação do arquivo requirements.txt

### Criação do projeto base com o mesmo nome do projeto (com espaço ponto no final) para que seja criado dentro do projeto

### Criação da aplicação core

### Criação dos diretórios "templates" e "static" dentro da aplicação core

### Configura  o básico no settings:

### Configura o porgresql no settings:

	DATABASES = {
	    'default': {
		'ENGINE': 'django.db.backends.postgresql',
		'NAME': 'fusion',
		'USER': '(nome do usuario)',
		'PASSWORD': '*******',
		'HOST': 'localhost',
		'PORT': '5432'
	    }
	}

### Configura a urls.py no projeto base "fusion"

	from django.urls import path, include
	from django.conf.urls.static import static
	from django.conf import settings

	urlpatterns = [
	    path('admin/', admin.site.urls),
	    path('', include('core.urls')),
	] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


### Cria arquivo "urls.py" na aplicação "core" e configura depois de criar as rotas:

	from django .url import path

	urlspatterns = [

	]
	
### No pgadmin cria um banco de dados no POSTGRESQL, com o nome do projeto.

### Abre arquivo "views.py" da aplicação "core":

### importa do pacote django views generic o TemplateView e Cria uma classe "IndexView" que herda de "TemplateWiew" informando o nome do template:

		from django.views.generic import TemplateView
		
		class IndexView(TemplateView):
    			template_name = 'index.html'
			
	
### Na "urls.py" da aplicação "core" e configura as rotas:

	Importa o "path" e o "IndexView" do arquivo "views.py" da aplicação "core"
	
		from django.url import path
		from .views import IndexView

	Define uma rota para raiz do projeto:
	
	urlspatterns = [
		path('', IndexView.as_view(), name='index'),
	]


## Adicionando conteúdo da página "index.html"


## Carregando os arquivos estáticos na página html:

### Informando o "{% load static % }" no início da página "index.html" para que seja
### renderizada os arquivos estáticos na página, informando a lingua a ser utilizada "pt-br" e
### colocando o título da página "fitlog".

    {% load static % }


### Carregar arquivos estáticos do "CSS" na página "index.html"

### Carregar imagens estáticas na página index.html

### Carregando arquivos estáticos do js na página index.html


=====================================================================================

### Até aqui o site carrega diretamente pela pagina index.html

## Próxima etapa será "Herança de Templates", onde o site será dividido em partes menores.
       
==================================================================================


