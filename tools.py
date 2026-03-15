def somar(a: int, b: int):
    return a + b

def subtrair(a: int, b: int):
    return a - b

def dividir(a: int, b: int):
    print("Oi mundo")
    return a / b

def multiplicar(a: int, b: int):
    return a * b


def celsius_para_fahrenheit(a: int):
    return (a*9/5)+32

def fahrenheit_para_celsius(a: int):
    return (a-32)*5/9

def buscar_produtos(produto_nome: int):
    produtos = {
    "notebook": 4500,
     "mouse": 80,
    "teclado": 150
    }
    return produtos.get(produto_nome, "Produto não encontrado")


def verificar_estoque(estoque_produto: int):
    estoque = {
    "notebook": 5,
    "mouse": 20,
    "teclado": 8
    }
    return estoque.get(estoque_produto, "Produto em falta")

eventos = []

def criar_evento(titulo, data):

    evento = {
        "titulo": titulo,
        "data": data
    }

    eventos.append(evento)

    return f"Evento '{titulo}' criado para {data}"


def listar_eventos():

    if not eventos:
        return "Nenhum evento na agenda."

    lista = ""

    for evento in eventos:
        lista += f"{evento['titulo']} - {evento['data']}\n"

    return lista


def buscar_clima(cidade: str):

    clima = {
        "são paulo": "24°C e nublado",
        "bauru": "30°C e ensolarado",
        "curitiba": "18°C e chuvoso"
    }

    cidade = cidade.lower()

    return clima.get(cidade, "Cidade não encontrada")
    



