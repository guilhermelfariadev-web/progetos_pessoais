import nltk
from nltk.chat.util import Chat, reflections

pares = [
    [

        r"oi|ola", 
        ["oi","ola"]
    ],

    [
        r"Qual e o seu nome?",
        ["Meu nome é Chatbot, e o seu?","Eu sou o Chatbot, e você?"]
    ],

    [
        r"como esta voce?|como vai voce?",
        ["Estou bem, obrigado! E você?", "Estou ótimo, e você?"]
    ],
]

def chatbot():
    print("Oi! Eu sou o Chatbot. Digite 'sair' para encerrar a conversa.")
    bot = Chat(pares, reflections)

    while True:
        try:
            response = bot.respond(input())
            print(response)
        except KeyboardInterrupt:
            break
chatbot()