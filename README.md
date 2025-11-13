# Django Blog

Pequeno projeto de blog em Django com posts em Markdown, categorias, comentários ...
## Requisitos

- Python 3.13+
- Virtualenv (recomendado)

## Estrutura principal

- `blog/models.py`: Category, Post, Comment
- `blog/views.py`: listagem, detalhe, filtro por categoria
- `blog/forms.py`: Form de comentário simples
- `templates/base.html`: Template base
- `blog/templates/blog/*.html`: Páginas de blog
