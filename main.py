class vehicle:
    def __init__(self,name,fuel,max):
        self.name = name
        self.fuel = fuel
        self.max = max
        
        
class BMW(vehicle):
    pass

BMW = BMW('BMW','Platinum',300)
print('vehicle name: ',BMW.name,'fuel type: ',BMW.fuel , 'max speed(km):' , BMW.max)

        
      
class ferrari(vehicle):
    pass

ferrari = ferrari('Ferrari','Petroleum',400)
print('vehicle name: ',ferrari.name,'fuel type: ',ferrari.fuel , 'max speed(km):' , ferrari.max)