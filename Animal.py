class Animal: 
	name="" 
	def __init__(self,name): 
		self.name=name 


	def eat(self): 
	    print(self.name+" is eating")

	def speak(self): 
	    print(self.name+" is speaking") 

dog=Animal("pitbull")
dog.eat()
dog.speak() 
