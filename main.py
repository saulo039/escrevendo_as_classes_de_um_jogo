class Heroi:
    def __init__(self, nome, idade, tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo

    def atacar(self):
        ataques = {
            "mago": "magia",
            "guerreiro": "espada",
            "monge": "artes marciais",
            "ninja": "shuriken"
        }

        ataque = ataques.get(self.tipo, "um ataque desconhecido")
        print(f"O {self.tipo} atacou usando {ataque}")


heroi = Heroi("Lee", 25, "monge")
heroi.atacar()
