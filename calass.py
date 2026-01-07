class Car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=int(year)
        self.age = 2026


    def strat_engin (self):

        print(f" {self.brand},{self.model},{self.year}")

    def car_age(self):
         print(self.age-self.year)









mycar=Car("tyota","camry","")

mycar.strat_engin()
mycar.car_age()








