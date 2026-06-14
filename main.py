class fruit:
    def __init__(self,name,color):
        self.name = name
        self.color = color

    def intro(self):
        print("Hello, I am",self.name, "and I am",self.color,"color")

apple = fruit("apple","red")
banana = fruit("banana","yellow")
apple.intro()
banana.intro()