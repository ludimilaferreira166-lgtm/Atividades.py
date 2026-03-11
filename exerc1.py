class Animal:
    def falar(self):
      print("O animal faz um som")

class Cachorro(Animal):
  pass

dog = Cachorro()
dog.falar()

#Class Animal
#class Cachorro
#por conta do def falar(self):


class Animal:
    def falar(self):
      print("O animal faz um som")

class Gato(Animal):
  pass

g = Gato()
g.falar()

#foi herdado


class Pessoa:
    def __init__(self, nome):
      self.nome = nome

class Aluno(Pessoa):
  pass

a = Aluno()
print(a.nome)

#foi criado dentro do metodo def __init__:
#porque foi herdado da class acima 

class Animal:
  def falar(self):
    print("O animal faz um som")

class Cachorro(Animal):
  def falar(self):
    print("O cachorro late")

dog = Cachorro()
dog.falar()

#print("o cachorro late")

class Veiculo:
    def mover(self):
        print("O veículo está se movendo")

class Moto(Veiculo):
    pass

m = Moto()


#herdou 

class Pessoa:
   def __init__ (self, nome, idade):
        self.nome = nome 
        self.idade = idade

class Aluno(Pessoa):
      def estudar(self):
        print(f"{self.nome} está estudando.")
            
class professor(Pessoa):
      def ensinar(self:):
            print(f"{self.nome} está ensinando.")

aluno1  = Aluno("João", 20)
professor1 = professor("Maria", 40)

aluno1.estudar()
professor1.ensinar()



class Animal:
      def __init__ (self, nome):
            self.nome = nome

class cachorro(Animal):
      def falar(self):
        return (f"{self.nome} au au!")
            
class gato(Animal):
      def falar(self);
      return (f"{self.nome} miau miau!")

      



