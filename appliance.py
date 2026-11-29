# parent class 
class appliance:
    def __init__(self,name,power,usage_time,electricity_rate):
        self._name=""
        self._power=0
        self._usage_time=0
        self._electricity_rate=0

        self.update_name(name)
        self.update_power(power)
        self.update_usage_time(usage_time)
        self.update_electricity_rate(electricity_rate)

        def get_name(self):
            return self._name
        def get_power(self):
            return self._power
        def get_usage_time(self):
            return self._usage_time
        def get_electricity_rate(self):
            return self._electricity_rate
        # update methods 

        def update_name(self,name):
            if not isinstance(name,str) or not name.strip():
                raise ValueError("name cannot be empty!")
            self._name=name.strip()

            def update_power(self,power):
                power=float(power)
                if power <=0:
                    raise ValueError("power must be greaterthan zero !")
                self._power=power
                def update_usage_time(self,usage_time):
                    usage_time=float(usage_time)
                    if usage_time <0 or usage_time>24:
                        raise ValueError("daily usage must be between o and 24 hours !")
                    self.usage_time=usage_time
                    def update_electricity_rate(self,rate):
                        rate=float(rate)
                        if rate <0:
                            raise ValueError("electricity rate cannot be negative .")
                        self._electricity_rate=rate
                        # calculate daily energy 

                        def calculate_energy(self):
                            return (self._power*self._usage_time)/1000
                        # calculate daily cost 
                        def calculate_cost(self):
                            return self.calculate_energy()*self._electricity_rate
                        #method to be overriden 
                        def get_type(self):
                            return"general appliance"
         #child class 1 
        class TV(appliance):
            def get_type(self):
                return "television"
            #child class 2 
            class AC(appliance):
                def get_type(self):
                    return "air conditioner"
                #child class 3 
                class frige(appliance):
                    def get_type(self):
                        return "refrigerator"
                    # child class 4 
                    class washingmachine(appliance):
                        def get_type(self):
                            return "washing machine"                
