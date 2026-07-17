# Imagem base com Python 3.14 (todos os scripts rodam com esta versão)
FROM python:3.14-slim

# Pasta de trabalho dentro do container
WORKDIR /aula

# Dependências primeiro (aproveita o cache do Docker entre builds)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código dos projetos da Aula 2
COPY . .

# Ao subir sem comando, abre um shell interativo dentro do container
CMD ["bash"]
