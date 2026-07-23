class car:
    def __init__(self,rangi,model,marka,yili):
        self.rangi=rangi
        self.model=model
        self.marka=marka
        self.yili=yili

car = car(input("rangi : "),input("model : "),input("marka : "),input("yili : "))


print(car.rangi, car.model, car.marka, car.yili)