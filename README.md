# smart_house.py

## Overall aproach
In this assignment we were required to implement an object-oriented system (Smart House System) without using built-in class mechanism and any syntax tied to this. We used dictionaries to represent classes and objects as we learned this in the lectures. Each class (dict) contains methods, a _classname (string), a _parent (which is important for single or multiple inheritance) and a _new which is basically a constructor to instantiate an object. Each object contains attributes like a name, location and a "pointer" to its class dict via _class. This logic allowed us to simulate object-oriented behavior manually. The method lookup function is find() which we always call when we use want to search for a method name in the current class or if not found, in their parents. As you can see in our children classes, Thermostat and camera have multiple parents (device and connectable) since they need to inherit methods from both parents so we decided to use a list for this and then when we call find() we create a Queue system where we always add the object and if we dont find the method we will look into the parents. Since thermostat has a list as parents, we just extend the Queue by both parents and loop through them in order to find the correct method. For the other children light that only has one parent, the logic is the same but we dont have to extend the list we simply just look up the method in their parent class. Call() is the function that uses find in order to locate and then execute a class method. We implemented object instantiation with the _new function. Each class has a "constructor" that returns a new object dictionary with all required attributes and a _class reference. 

find(cls, method_name) Finds the given method in the given class or its parent class and returns it if it exists. It uses a queue to visit the class
hierarchy and pops the classes if they are visited. If the method exists in the current class dictionary the method is returned, else it searches in _parent dictionaries. this function is vital for the call function. without it you could not call the correct method.

call(obj, method_name, *args) calls a method on a given object. It uses find(obj["_class"], method_name) to get the method and then calls it with the object as the first argument. it makes it possible to call any method on any object in this class system.

### Device
device_new(name, location, base_power, status="off") creates a base Device object with the basic attributes. It checks if arguments are the correct type and returns a dictionary with those arguments and _class = Device. it is the base constructor for all smart devices

toggle_status(obj) Turns a device on if its off and off if its on. simulates real life usability 

abs_describe_device(obj) and abs_get_power_consumption(obj) are abstract methods that must be implemented and overwritten by child classes. If they are not overwritten and are called they raise a NotImplementedError

The Device dictionary stores all Device methods the classname and if it has a parent. It serves as the base class from which all devices inherit

### Connectable
connect(obj, ip) checks if ip is a string and then connects a device to the ip address and marks it as connected. is a method of the Connectable class

disconnect(obj) disconnects a device from the network

is_connected(obj) checks the connection status of a device and returns True or False

connectable_new(name) creates a new Connectable object and gives it a name and returns a dictionary with the class, name, connected status and ip placeholders.

Connectable dictionary defines the Connectable class and its methods and has _parent = None, because it inherits from nothing. 

### Abstract methods
Because all device classes have these two methods, we have combined them into one method. In the two methods, we analysed which class the method was called from and returned the respective solution.

get_power_consumption(obj) it calculates the power consumption based on the device type and device specifications. It does this for all device types. 

describe_device(obj) returns a string describing the given device and is also a method of all device types.

### Light
light dictionary defines the light class. It inherits from Device 

light_new(name, location, base_power, status, brightness) creates a new light object inheriting from Device. it does this by using device_new with the arguments from light_new and adding the brightness feature and adding _class = Light, which helps with identifying the class.

### Thermostat
set_target_temperature(obj, temp) Changes the target temperature of a thermostat.

get_target_temperature(obj) Returns the current target temperature

Thermostat dictionary contains all thermostat methods _parent = [Device, Connectable] (which is the inheritance and allows finding parent methods) and the classname (Thermostat), which allows differentiation between devices in certain methods, like get_power_consumption.

thermostat_new(name, location, base_power, status, room_temperature, target_temperature) creates a new thermostat object taht inhertis from both Device and Connectable. it calls Device_new which gives it all device properties and adds the attributes room temperature, which is the actual measured temperature in the environment and target_temperature the desired setpoint the thermostat wants to reach. connected and ip are the attributes coming from Connectable (so it can connect to a network or hub). 

### Camera
camera_new(name, location, base_power, status, resolution_factor) Creates a Camera object that inherits both Device and Connectable. it also calls device_new to inherit device properties and adds resolution_factor that represents camera quality and affects power usage. connected which is initially False and ip that is initially None and can be changed later. 

### Smart House Management
SmartHouseManagement_new(name) creates a controller object that stores all devices in the smart house. Initializes a new object with a name and an empty list of devices. We added a new method add_devices where we can add instantiated devices so that the management knows which devices belong to it. We decided to use this method instead of a global dictionary because we think its more like practical systems where you setup your management system and then add the devices that are in your house. 

add_devices(obj, device) adds one or more device objects into the management system, by checking if device is an individual device or a list of devices and uses append() or extend() accordingly.

calculate_total_power_consumption(obj, search_type=None, search_room=None) calculates the total power used by all devices, with optional filtering by device type and/or room. it iterates through all devices in the managers devices list filters according to search_type adn search_room and calls get_power_consumption for each device that qualifies and adds the total scores up. 

get_all_device_description(obj, search_type=None, search_room=None) gets all descriptions of devices stored in the management system with the same filtering option for type and room. it works the same as calculate_total_power_consumption, but instead of adding powers it concatenates the descriptions of the relevant devices.

get_all_connected_devices(obj, ip=None) returns details about devices that are currently connected to a specific ip or all connected ones if no ip is given. It filters out devices that don't have an ip or not the correct one and then adds the remaining devices descriptions and power consumptions into a dictionary where the key is the name of the device and the value a list containing the description and the power consumption. 

SmartHouseManagement dictionary defines the behaviour of the class. it contains methods, classname and parent.



# AI Prompts 
ChatGPT: how do i edit a file in a gitlab project?
ChatGPT: how do i clone a project to vscode from gitlab?
ChatGPT: how do i push my code back from vscode to gitlab?

ChatGPT: How can I find a certain variable in nested dictionaries using a while loop?

ChatGPT: how does time.time work and what unit is returned?

ChatGPT: time.time always returns 0.000000 milliseconds could it be that it rounds it to zero and if thats the case is there another option which is more accurate?

ChatGPT: I have a global dictionary where i add all test that i want to execute but if my function that runs all the tests imports the dictionary its always empty, what could be the problem?

Perplexity: I implemented my select function that selects testing functions that contain a certain "string" or with verbose=True finds if it is a var e.g. not a function. how can i connect this python file/logic to the command line e.g. implement my own command

ChatGPT: Is it possible to check immediately if a function input is not allowed like inside the def(...) or do I have to use isinstance or just rely on type hints?

ChatGPT: If I want to assert that dict.values() is equal to a list of all values it always gives an Assertionerror even tho the values are correct, what could be the problem?


# test_smart_house.py
### find and call
test_find_returns_function() tests if the find function returns a callable function which is important for call()

test_find_returns_methodname() tests if find found the correct function by using the name

test_find_in_parentslist() tests if a object (e.g. thermostat) has two parents, both parent methods can be found e.g. the queue structure works 

test_call_non_existing_function() tests if call which returns find(...) gets a NotImplementedError if we use a non existing method

### Device
test_device_toggle_status tests if the toggle method of device is correctly executed for all child classes

test_device_abstract_methods() tests if a method, which is abstract and therefore not implemented raises a NotImplementedError 

test_device_new() tests if the values are correctly stored in the dictionary if a new device class is created

### Connectable
test_connectable_connect() checks if we can connect a device to a ip. After connect the ip should be set and connected is set on true

test_connectable_dissconnect() checks if we can disconnect a device. After  dissconnect connected should be set on False

test_connectable_is_connected(): checks if the connection status is returned correctly. When adevice is connected it should return True otherwise it should return False

test_connectable_new() tests if the values are correctly stored in the dictionary if a new connectable class is created

### Camera
test_camera_get_power_consumption_on(): checks if power consumption is calculated correctly when camera is on
test_camera_get_power_consumption_off(): does the same except camera is off

test_camera_description_includes_ip_and_connection_status(): tests if the camera description actually adds the ip and connection status once they have been changed

test_camera_new() tests if the values are correctly stored in the dictionary if a new camera class is created

### Light
test_light_get_power_consumption_on() checks if power consumption is calculated correctly when light is on
test_light_get_power_consumption_off() checks if power consumption is calculated correctly when light is off

test_light_description_includes_status_and_location_and_brightness() tests if light description includes status, location and brightness

test_light_new() tests if the values are correctly stored in the dictionary if a new light class is created

### Thermostat
test_thermostat_get_power_consumption_on() checks if power consumption is calculated correctly when thermostat is on
test_thermostat_get_power_consumption_off() checks if power consumption is calculated correctly when thermostat is off

test_thermostat_description_includes_status_and_location_target_temperature_and_room_temperature() tests if thermostat description includes status, location, target temperature and room temperature

test_thermostat_set_target_temperature() tests if the temperature is correctly changed

test_thermostat_get_target_temperature() tests if the correct temperature is returned

test_thermostat_new() tests if the values are correctly stored in the dictionary if a new thermostat class is created

### Management
test_management_add_devices(): tests if devices were added to the management class

test_management_calculate_total_power_consumption(): tests if the power consumption of all devices in the smart home system were added correctly

test_management_filter_by_room(): checks if management can differentiate between rooms when calling a function like calculate_total_power_consumption

test_management_filter_by_type(): checks if management can differentiate between types of devices

test_management_get_all_connected_devices(): tests whether get_all_connected_devices gives the devices connected to one ip 

test_management_description_contains_device_names(): checks whether get_all_device_description actually gives description of all devices by checking for the names of the devices

test_management_new() tests if the values are correctly stored in the dictionary if a new management class is created




