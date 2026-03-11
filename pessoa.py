class Pessoa:
       def __init__ (self, nome, idade):
        self.nome = nome 
        self.idade = idade

class Aluno(Pessoa):
      def estudar(self):
        print(f"{self.nome} está estudando.")
            
class Professor(Pessoa):
      def ensinar(self):
            print(f"{self.nome} está ensinando.")

