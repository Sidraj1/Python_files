# class n:
#     a=23
#     def m(self,b):
#         self.b=b
#         print(b)
# obj=n()

class animal:
    def speak(self):
        print("animal speak")

class dog(animal):
    def speak(self):
        print("dog barks")

Dog=dog()
dog.speak()
