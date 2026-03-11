class Animal:
  def falar(self):
    print("O animal faz um som")

class Cachorro(Animal):
  def falar(self):
    print("O cachorro late")

dog = Cachorro()
dog.falar()
