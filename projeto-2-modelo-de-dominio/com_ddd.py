QUANTIDADE_MAXIMA_DE_LIVROS_NO_ACERVO = 5
VALOR_MULTA_POR_DIA = 2


class Livro:
    """"
    A classe Livro é um modelo de domínio com 2 atributos

    titulo: str - título do livro
    disponivel: bool - indica se o livro está disponível para empréstimo
    """
    
    def __init__(self, titulo, disponivel):
        self.titulo = titulo
        self.disponivel = True

    
class Biblioteca:
    """"
    A classe Biblioteca é um modelo de domínio com 1 atributo

    livros: list - lista de livros disponíveis na biblioteca
    """
    
    def __init__(self):
        self.livros = []   

    def adicionar_livro(self, titulo):
        if len(self.livros) >= QUANTIDADE_MAXIMA_DE_LIVROS_NO_ACERVO:
            raise Exception("Não é possível adicionar mais livros. Limite atingido.")
        self.livros.append(Livro(titulo, True))


    def emprestar(self, livro):
        if not livro.disponivel:
            raise Exception(f"O livro '{livro.titulo}' não está disponível para empréstimo.")
        livro.disponivel = False


    def devolver(self, livro, dias_atraso):
        livro.disponivel = True
        if dias_atraso > 0:
            return dias_atraso * VALOR_MULTA_POR_DIA
        return 0
    

def main():
    biblioteca = Biblioteca()

    for i in range(1, 6):
        biblioteca.adicionar_livro(f"Livro {i}")

    # for livro in biblioteca.livros:
    #     print(f"{livro.titulo}")


    # regra dos 5 livros ok
    # livro = Livro("Livro 6", True)
    # try:
    #     biblioteca.adicionar_livro(livro.titulo)
    # except Exception as e:
    #     print(e)


    # regra de empréstimo ok
    # try:
    #     biblioteca.emprestar(biblioteca.livros[0])
    #     print(f"Livro '{biblioteca.livros[0].titulo}' emprestado com sucesso.")
    #     biblioteca.emprestar(biblioteca.livros[0])
    #     print(f"Livro '{biblioteca.livros[0].titulo}' emprestado com sucesso.")
    # except Exception as e:
    #     print(e)


    # try:
    #     valor_multa = biblioteca.devolver(biblioteca.livros[0], 10)
    #     if valor_multa <= 0:
    #         print(f"Livro '{biblioteca.livros[0].titulo}'  sem multa.")
    #     else:
    #         print(f"Livro '{biblioteca.livros[0].titulo}' devolvido com multa de R$ {valor_multa}.")
    # except Exception as e:
    #     print(e)














if __name__ == "__main__":
    main()
