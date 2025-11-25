#find and call
def find(cls, method_name):
    #handle multiple inheritance with queue system
    visit = [cls]

    while visit:
        current = visit.pop(0)

        if method_name in current: #if method is implemented in object
            return current[method_name]
        
        parents = current["_parent"] #if method is not in object, we define a new variable/list parents
        if not parents:
            continue
        if isinstance(parents, list): #camera and thermostat have list as parent (device, connectable)
            visit.extend(parents)
        else: #light only has device as parent
            visit.append(parents)

    raise NotImplementedError(f"Method {method_name} not implemented")

def call(obj, method_name, *args):
    method = find(obj["_class"], method_name)
    return method(obj, *args)


#device class
def device_new(name: int, location: str, base_power: int, status: str ="off"): #create a device object
    if all(isinstance(x, str) for x in (name, location, status)) and isinstance(base_power, (int, float)):
        return {
            "name": name,
            "location": location,
            "base_power": base_power,
            "status": status,
            "_class": Device
        }
    else:
        raise ValueError("Wrong argument type(s)")

def toggle_status(obj):
    if obj["status"] == "on": #checks obj status if on/off and toggles it
        obj["status"] = "off"
    else:    
        obj["status"] = "on"

def abs_describe_device(obj):
    raise NotImplementedError("Subclasses of device must implement this function!")

def abs_get_power_consumption(obj):
    raise NotImplementedError("Subclasses of device must implement this function!")

Device = {  #dict for devices
    "toggle_status": toggle_status,
    "describe_device": abs_describe_device, #abstract method
    "get_power_consumption": abs_get_power_consumption, #abstract method
    "_classname": "Device",
    "_parent": None,
    "_new": device_new
} 

#connectable class
def connect(obj, ip: str): #method for connectable
    if not isinstance(ip, str):
        raise ValueError("Wrong argument type(s)")
    obj["ip"] = ip
    obj["connected"] = True

def disconnect(obj):   #method for connectable
    obj["connected"] = False

def is_connected(obj):   #method for connectable
    return obj["connected"]

def connectable_new(name: str):  #creation of an object of class connectable
    if isinstance(name, str):
        return {
            "name":name,
            "connected":False,
            "ip":None,
            "_class":Connectable
        }
    else:
        raise ValueError("Wrong argument type(s)")

Connectable = {   #dict for connectable class
    "connect":connect,
    "disconnect":disconnect,
    "is_connected":is_connected,
    "_classname":"Connectable",
    "_parent":None,
    "_new": connectable_new
}


#abstract methods
def get_power_consumption(obj): 
    if obj["_class"]["_classname"] == "Light":
        if obj["status"] == "on":
            return round(obj["base_power"]*(obj["brightness"]/100))
        else:
            return 0 #status = off
    elif obj["_class"]["_classname"] == "Thermostat":
        if obj["status"] == "on":
            if obj["target_temperature"] == obj["room_temperature"]: # no power consumption according to formula provided
                return 0
            else:
                return obj["base_power"] * abs(obj["target_temperature"] - obj["room_temperature"]) 
        else:
            return 0 #status off
    elif obj["_class"]["_classname"] == "Camera":
        if obj["status"] == "on":
            return round(obj["base_power"] * obj["resolution_factor"])
        else:
            return 0 #status = off

def describe_device(obj):   
    if obj["_class"]["_classname"] == "Light":
        return f'The {obj["name"]} Smart Light is located in the {obj["location"]}, is currently {obj["status"]}, and is currently set to {obj["brightness"]}% brightness.'
    elif obj["_class"]["_classname"] == "Thermostat":
        return f"The {obj["name"]} Smart Thermostat is located in the {obj["location"]}, is currently {obj["status"]},"\
        f"and is currently set to {obj["target_temperature"]} degrees Celsius in an {obj["room_temperature"]} degree room. "\
        f"It is currently connected to server {obj["ip"]}."
    elif obj["_class"]["_classname"] == "Camera":
        rf = obj["resolution_factor"]
        if rf < 5:
            res = "low"
        elif rf < 10:
            res = "medium"
        else:
            res = "high"
        desc = (f"The {obj['name']} Smart Camera is located in the {obj['location']},"\
                f"is currently {obj['status']}, and is a {res} resolution sensor. ")
        if obj["connected"]:
            desc += f"It is currently connected to {obj['ip']}."
        else:
            desc += "It is currently disconnected."
        return desc


#Light class
Light = {   #dict for light class
    "get_power_consumption":get_power_consumption,
    "describe_device":describe_device,
    "_classname":"Light",
    "_parent":Device
}

def light_new(name: str, location: str, base_power: int, status: str, brightness: int = 0):  #creation of an object of class light inheriting from device
    if all(isinstance(x, str) for x in (name, location, status)) and all(isinstance(x, (int, float)) for x in (base_power, brightness)):
        obj = device_new(name,location,base_power,status) # inherits attributes from device
        obj["brightness"] = brightness #adds new attributes for light
        obj["_class"] = Light #changes _class to light
        return obj
    else:
        raise ValueError("Wrong argument type(s)")


#Thermostat class
def set_target_temperature(obj, temp: int): #change the target temperature
    if not isinstance(temp, (int, float)):
        raise ValueError("Wrong argument type(s)")
    obj["target_temperature"] = temp

def get_target_temperature(obj):
    return obj["target_temperature"]

Thermostat = {  #dict for thermostat class
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    "set_target_temperature": set_target_temperature,
    "get_target_temperature": get_target_temperature,
    "_classname": "Thermostat",
    "_parent": [Device, Connectable]
}

def thermostat_new(name: str, location: str, base_power: int, status: str, room_temperature: int, target_temperature: int): #creation of a thermostat object
    if all(isinstance(x, str) for x in (name, location, status)) and all(isinstance(x, (int, float)) for x in (base_power, room_temperature, target_temperature)):
        obj = device_new(name, location, base_power, status) #inherits attributes from device
        obj["room_temperature"] = room_temperature #new attributes
        obj["target_temperature"] = target_temperature
        obj["connected"] = False
        obj["ip"] = None
        obj["_class"] = Thermostat #new classtype Thermostat
        return obj    
    else:
        raise ValueError("Wrong argument type(s)")


#Camera class
Camera = { #dict for camera class
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    "_classname": "Camera",
    "_parent": [Device, Connectable]
}

def camera_new(name: str, location: str, base_power: int, status: str, resolution_factor: int):
    if all(isinstance(x, str) for x in (name, location, status)) and all(isinstance(x, (int, float)) for x in (base_power, resolution_factor)):
        obj = device_new(name, location, base_power, status)
        obj["resolution_factor"] = resolution_factor
        obj["connected"] = False
        obj["ip"] = None
        obj["_class"] = Camera
        return obj
    else:
        raise ValueError("Wrong argument type(s)")


#Management class
def add_devices(obj, device): #add device(s)
    if isinstance(device, list):
        obj["devices"].extend(device)
    elif isinstance(device, dict): #dict not object because everything is object
        obj["devices"].append(device)
    else:
        raise ValueError("Wrong argument type(s)")

def calculate_total_power_consumption(obj, search_type=None, search_room=None):
    power_consumption = 0
    for i in obj["devices"]:
        if i["_class"]["_classname"] == search_type or search_type is None: #filter for type
            if i["location"] == search_room or search_room is None: #filter for room
                power_consumption += call(i,"get_power_consumption")
    return power_consumption

def get_all_device_description(obj, search_type=None, search_room=None):
    desc = (f"")
    for d in obj["devices"]:
        if d["_class"]["_classname"] == search_type or search_type is None: #filter for type
            if d["location"] == search_room or search_room is None:
                desc += call(d, "describe_device") + "\n" #maybe this does not concatenate strings correctly
    return desc

def get_all_connected_devices(obj, ip=None):
    if not isinstance(ip, str) and ip is not None: #None is not a str, so this would raise ValueError without ip is not None
        raise ValueError("Wrong argument type(s)")
    connected_devices = {}
    for i in obj["devices"]:
        # only consider connected devices with the given IP
        if "ip" in i and i["ip"] == ip:
            connected_devices[i["name"]] = [
                call(i, "get_power_consumption"),
                call(i, "describe_device")
            ]
    return connected_devices

def SmartHouseManagement_new(name: str):
    if isinstance(name, str):
        return {
            "name": name,
            "devices": [],
            "_class": SmartHouseManagement
        }
    else: 
        raise ValueError("Wrong argument type(s)")
    

SmartHouseManagement = { #dict for smarthousemanagement class
    "add_devices": add_devices,
    "calculate_total_power_consumption": calculate_total_power_consumption,
    "get_all_device_description": get_all_device_description,
    "get_all_connected_devices": get_all_connected_devices,
    "_classname": "smarthousemanagement",
    "_parent": None
}


#some testing of methods
if __name__ == "__main__": 

    living_room_camera = camera_new("New RGB Camera", "Living Room", 500, "on", 8)
    bathroom_thermostat = thermostat_new("Towel Thermostat", "Bathroom", 1200, "on", 18, 24)
    bedroom_light = light_new("Bedtable Light", "Bedroom", 300, "off", 70)
    management_sytem = SmartHouseManagement_new("Manager")

    call(living_room_camera, "connect", "1.1.1.1")
    print(call(living_room_camera, "describe_device"))
    print("Power consumption:", call(living_room_camera, "get_power_consumption"), "\n")

    call(bathroom_thermostat, "connect", "10.10.10.4")
    print(call(bathroom_thermostat, "describe_device"))
    print("Power consumption:", call(bathroom_thermostat, "get_power_consumption"), "\n")

    call(bedroom_light, "toggle_status")
    print(call(bedroom_light, "describe_device"))
    print("Power consumption:", call(bedroom_light, "get_power_consumption"), "\n")

    broken_camera = camera_new("Broken Camera", "Living Room", 500, "on", 5) #need to make sure that certain attributes are either of type str or int
    call(broken_camera, "connect", "1.1.1.1") #type hints dont make sure that the input is correct, for example if we have str as rf input, an error occurs
    print(call(broken_camera, "describe_device")) #
    print("Power consumption:", call(broken_camera, "get_power_consumption"), "\n")

    call(management_sytem, "add_devices", living_room_camera)
    call(management_sytem, "add_devices", bathroom_thermostat)
    call(management_sytem, "add_devices", bedroom_light)
    print(call(management_sytem, "get_all_device_description"), "\n")
    print("Total power consumption:", call(management_sytem, "calculate_total_power_consumption"))
    print(call(management_sytem, "get_all_connected_devices", "10.10.10.4"))