class SmartHomeController:
    def __init__(self):
        self.devices = {
            "lights": {"status": False, "brightness": 100} ,
            "fan": {"status": False, "speed": 50} ,
            "heater" : {"status": False, "temperature": 31.5} ,    

        }
        self.history = []
        print("Smart Home Controllor ready")

    def get_status(self):
        return self.devices
    
    def execute_action(self, target, action, params={}):
        if target == "lights":
            return self._control_lights(action, params)
        elif target == "fan":
            return self._control_fan(action, params)
        elif target == "heater":
            return self._control_heater(action, params)
        elif target == "all":
            results = []
            results.append(self._control_lights("off", {}))
            results.append(self._control_fan("off", {}))
            results.append(self._control_heater("off", {}))
            return ", ".join(results)
        else:
            return f"Unknown device: {target}"
        
    def _control_lights(self, action, params={}):
        if action == "on":
            self.devices["lights"]["status"] = True
            msg = "Lights turned on"
        elif action == "off":
            self.devices["lights"]["status"] = False
            msg = "Lights turned off"
        elif action == "dim":
            brigthness = params.get("brigthness", 50)
            self.devices["lights"]["brightness"] = brigthness
            msg = f"Lights dimmed to: {brigthness}%"
        else:
            msg = f"Unknown Lights action: {action}"
        self.history.append(msg)
        return msg
    
    def _control_fan(self, action, params={}):
        if action == "on":
            self.devices["fan"]["status"] = True
            msg = "Fan turned on"
        elif action == "off":
            self.devices["fan"]["status"] = False
            msg = "Fan turned off"
        elif action == "speed":
            speed = params.get("speed", 50)
            self.devices["fan"]["speed"] = speed
            msg = f"Fan speed set to: {speed}%"
        else:
            msg = f"Fan action not recognised: {action}"
        self.history.append(msg)
        return msg
    
    def _control_heater(self, action, params={}):
        if action == "on":
            self.devices["heater"]["status"] = True
            msg = "Heater turned on"
        elif action == "off":
            self.devices["heater"]["status"] = False
            msg = "Lights turned off"
        elif action == "set":
            temperature = params.get("temperature", 24.2)
            self.devices["heater"]["temperature"] = temperature
            msg = f"Heater temperature set to: {temperature}"
        else:
            msg = f"Error unknown heater input: {action}"
        self.history.append(msg)
        return msg
    
if __name__ == "__main__":
    home = SmartHomeController()
    print(home.get_status())
    print(home.execute_action("lights", "on"))
    print(home.execute_action("lights", "dim", {"brightness": 40}))
    print(home.execute_action("lights", "test"))
    print(home.get_status())
