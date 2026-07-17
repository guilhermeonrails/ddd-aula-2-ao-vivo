""""
Implementação de Value Objects com DDD (Domain Driven Design)
"""

import requests
from email_validator import validate_email, EmailNotValidError


class Email:
    enderco: str

    def __init__(self, endereco: str):
        try:
            validate_email(endereco)
        except EmailNotValidError:
            raise ValueError("Email Inválido") 
        self.enderco = endereco


class Cep:
    valor: str

    def __init__(self, valor: str):
        self.valor = valor  # chama o setter para validação

    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, valor: str):
        if len(valor) != 8 or not valor.isdigit():
            raise ValueError("CEP Inválido")
        
        resposta = requests.get(f'https://viacep.com.br/ws/{valor}/json/')
        
        dados = resposta.json()
        if "erro" in dados:
            raise ValueError("CEP Inválido")
        
        self._valor = valor


def main():
    try:
        cep = Cep("01310930")
        cep.valor = "0123"  # válido
        print("CEP cadastrado com sucesso: ", cep.valor)
    except ValueError as e:
        print("Erro ao cadastrar:", e)














    # try:
    #     cliente_email = Email("guilherme@email.com") 
    #     print("Cliente cadastrado com sucesso: ", cliente_email.enderco)
    # except ValueError as e:
    #     print("Erro ao cadastrar cliente:", e)



if __name__ == "__main__":
    main()