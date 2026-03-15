import os
import json
from openai import OpenAI
from tools import somar, multiplicar, subtrair, dividir, celsius_para_fahrenheit, fahrenheit_para_celsius, buscar_produtos, verificar_estoque, criar_evento, listar_eventos, buscar_clima
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
client = Groq()

tools = [
    {
        "type": "function",
        "function": {
            "name": "somar",
            "description": "somar",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "valor1"
                    }, "b":{
                        "type": "integer",
                        "description": "valor2"
                    }
                },
                "required": ["a","b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "subtrair",
            "description": "subtrair",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "valor1"
                    }, "b": {
                        "type": "integer",
                        "description": "valor2"
                    }
                    
                },
                "required": ["a","b"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "dividir",
            "description": "divide 2 valores",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "valor1"
                    }, "b": {
                        "type": "integer",
                        "description": "valor2"
                    }
                    
                },
                "required": ["a","b"]
            }
        }
    },


    {
        "type": "function",
        "function": {
            "name": "multiplicar",
            "description": "multiplicar",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "valor1"
                    }, "b": {
                        "type": "integer",
                        "description": "valor2"
                    }
                    
                },
                "required": ["a","b"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "celsius_para_fahrenheit",
            "description": "celsius_para_fahrenheit",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "valor1"
                    }, 
                    
                },
                "required": ["a"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "fahrenheit_para_celsius",
            "description": "fahrenheit_para_celsius",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "valor1"
                    }, 
                },
                "required": ["a"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "buscar_produtos",
            "description": "buscar_produtos",
            "parameters": {
                "type": "object",
                "properties": {
                    "pedido_id": {
                        "type": "integer",
                        "description": "produto_nome"
                    }
                },
                "required": ["produto_nome"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "verificar_estoque",
            "description": "verificar a quantidade de produto no estoque",
            "parameters": {
                "type": "object",
                "properties": {
                    "pedido_id": {
                        "type": "integer",
                        "description": "estoque_produto"
                    }
                },
                "required": ["estoque_produto"]
            }
        }
    },

 {
    "type": "function",
    "function": {
        "name": "criar_evento",
        "description": "cria um evento na agenda",
        "parameters": {
            "type": "object",
            "properties": {
                "titulo": {
                    "type": "string",
                    "description": "titulo do evento"
                },
                "data": {
                    "type": "string",
                    "description": "data do evento"
                }
            },
            "required": ["titulo", "data"]
        }
    }
 },

 {
    "type": "function",
    "function": {
        "name": "listar_eventos",
        "description": "mostra todos os eventos da agenda",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    }
 },



    {
        "type": "function",
        "function": {
            "name": "buscar_clima",
            "description": "Retorna o clima da cidade",
            "parameters": {
                "type": "object",
                "properties": {
                    "cidade": {
                        "type": "string",
                        "description": "cidade"
                    }
                },
                "required": ["cidade"]
            }
        }
    }
]






def perguntar(pergunta: str):
    response = client.chat.completions.create(
        # model="gpt-4o-mini",
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Você é um assistente que decide qual função usar."},
            {"role": "user", "content": pergunta}
        ],
        tools=tools,
        tool_choice="auto",
        temperature=0
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        print(f"Tool chamada: {tool_name}")
        print(f"Argumentos: {args}")

        if tool_name == "somar":
            return somar(**args)
        
        if tool_name == "subtrair":
            return subtrair(**args)
        
        if tool_name == "dividir":
            return dividir(**args)

        if tool_name == "multiplicar":
            return multiplicar(**args)
        
        if tool_name == "celsius_para_fahrenheit":
            return celsius_para_fahrenheit(**args)
        
        if tool_name == "fahrenheit_para_celsius":
            return fahrenheit_para_celsius(**args)
        
        if tool_name == "buscar_produtos":
            return buscar_produtos(**args)
        
        if tool_name == "verificar_estoque":
            return verificar_estoque(**args)
        
        if tool_name == "criar_evento":
            return criar_evento(**args)
        
        if tool_name == "listar_eventos":
            return listar_eventos(**args)
        
        if tool_name == "buscar_clima":
            return buscar_clima(**args)
        
    return message.content


print(perguntar("Criar evento reunião amanhã"))
print(perguntar("Mostrar meus eventos"))