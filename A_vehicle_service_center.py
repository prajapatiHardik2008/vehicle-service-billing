class two_wheeler:
    def __init__(self,service):
        self.service = service
    def getimfo(self):
        service = {
                    "break_check":300,
                    "Oil_changeing":500,
                    "Light_service":900 
                  }
        print(f"\n ----------Your bill---------- \n 1st Service  {service[self.service]}")
print("1 for Two wheeler \n 2 for three wheeler ")
class three_wheeler:
    def __init__(self,service):
        self.service = service
    def getimfo(self):
        service = {
                    "break_check":350,
                    "Oil_changeing":550,
                    "Light_service":950 
                  }
        print(f"\n ----------Your bill---------- \n 1st Service  {service[self.service]}")

vehicle_type = int(input("Enter vehicle type "))

if(vehicle_type == 1):
    service = input("Enter your service ")
    a = two_wheeler(service)
    a.getimfo()
elif(vehicle_type == 2):
    service = input("Enter your service ")
    a = three_wheeler(service)
    a.getimfo()
    