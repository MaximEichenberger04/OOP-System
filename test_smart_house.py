# READ: If you write a test, then provide an explanation of this test case in the README.md
import smart_house
import time
import sys

#test_running
tests_to_be_executed = {}

def run_selected_tests(select_pattern=None, verbose=False):
    global tests_to_be_executed 
    if verbose == True:
        for i in globals():
            if i.startswith("test_") and not callable(globals()[i]):
                #if the object also starts with test but IS NOT a function
                print(f"{i} is a variable in globals")
    for key, value in globals().items(): #iterate over keys
        if key.startswith("test_") and callable(value): #check if key stars with test and is a function
            if select_pattern is None or select_pattern in key: #no select_pattern given = executes ALL tests
                print(f"Running test: {key}")
                print(f"Function object: {value}")
                tests_to_be_executed[key] = value

def execute_tests(obj):
    global tests_to_be_executed
    results = {"Pass": 0, "Fail": 0, "Error": 0}
    for key, value in tests_to_be_executed.items(): #test automation with introspection 
        if not key.startswith("test_"): #everything that does not start with test_ is not needed
            continue
        if callable(value): #check if it is a callable function, obj/var that could start with test should not be considered
            try:
                value()
                results["Pass"] += 1 #test passed
            except AssertionError:
                results["Fail"] += 1 #test failed
            except Exception:
                results["Error"] += 1 #test is broken
    print(f"{results["Pass"]} Tests passed, {results["Fail"]} Tests failed and {results["Error"]} Tests caused an error.")


#testing of find and call
def test_find_returns_function():
    t1 = time.perf_counter()
    result = smart_house.find(smart_house.Light, "describe_device")
    assert callable(result) #checks if find is callable
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_find_returns_function took {duration:.6f} milliseconds long")

def test_find_returns_methodname():
    t1 = time.perf_counter()
    result = smart_house.find(smart_house.Light, "describe_device")
    assert result.__name__ == "describe_device" #checks if find found the right function by name
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_find_returns_methodname took {duration:.6f} milliseconds long")

def test_find_in_parentslist():
    t1 = time.perf_counter()
    device = smart_house.find(smart_house.Thermostat, "toggle_status")
    connectable = smart_house.find(smart_house.Thermostat, "connect")
    assert callable(device) and callable(connectable) #checks if both parent methods are callable
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_find_in_parentslist took {duration:.6f} milliseconds long")

def test_call_non_existing_function():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    var = False
    try:
        smart_house.call(camera, "not_a_function") #should raise error
    except NotImplementedError:
        var = True
    finally:
        assert var == True
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_call_non_existing_functions took {duration:.6f} milliseconds long")


#testing of device class
def test_device_toggle_status():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(light, "toggle_status")    
    smart_house.call(camera, "toggle_status")
    smart_house.call(thermostat, "toggle_status")
    assert light["status"] == "off" and camera["status"] == "off" and thermostat["status"] == "off" #check if the devices are turned off
    smart_house.call(light, "toggle_status")    
    smart_house.call(camera, "toggle_status")
    smart_house.call(thermostat, "toggle_status")
    assert light["status"] == "on" and camera["status"] == "on" and thermostat["status"] == "on" #check if the devices are turned off
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_device_toggle_status took {duration:.6f} milliseconds long")

def test_device_abstract_methods():
    t1 = time.perf_counter()
    temp = smart_house.device_new("device1", "Bathroom", 100)
    var = False
    try:
        smart_house.call(temp, "toggle_status") #should not
        smart_house.call(temp, "get_power_consumption") #should raise Error
    except NotImplementedError:
        var = True
    finally:
        assert var == True
    del temp
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_device_abstract_methods took {duration:.6f} milliseconds long")

def test_device_new():
    t1 = time.perf_counter()
    temp = smart_house.device_new("device1", "Bathroom", 100)
    x = []
    for i in temp.values():
        x.append(i)
    assert x == ["device1", "Bathroom", 100, "off", smart_house.Device]
    del temp
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_device_new took {duration:.6f} milliseconds long")


#testing of connectable class
def test_connectable_connect():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(camera, "connect", "1.1.1.1")
    smart_house.call(thermostat, "connect", "2.2.2.2")
    assert camera["ip"] == "1.1.1.1" #check if camera is connected to the correct ip
    assert camera["connected"] == True
    assert thermostat["ip"] == "2.2.2.2" #check if thermostat is connected to the correct ip
    assert thermostat["connected"] == True
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_connectable_connect took {duration:.6f} milliseconds long")

def test_connectable_disconnect():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(camera, "connect", "1.1.1.1")
    smart_house.call(camera, "disconnect")
    smart_house.call(thermostat, "connect", "2.2.2.2")
    smart_house.call(thermostat, "disconnect")
    assert camera["ip"] == "1.1.1.1" #check if camera still remebers the ip
    assert camera["connected"] == False
    assert thermostat["ip"] == "2.2.2.2" #check if thermostat still remebers the ip
    assert thermostat["connected"] == False
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 -t1)*1000
    print(f"test_connectable_disconnect took {duration:.6f} milliseconds long")

def test_connectable_is_connected():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(camera, "connect", "1.1.1.1")
    smart_house.call(thermostat, "connect", "2.2.2.2")
    assert smart_house.call(camera, "is_connected") == True
    assert smart_house.call(thermostat, "is_connected") == True
    smart_house.call(camera, "disconnect")
    smart_house.call(thermostat, "disconnect")
    assert smart_house.call(camera, "is_connected") == False
    assert smart_house.call(thermostat, "is_connected") == False
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_connectable_is_connected took {duration:.6f} milliseconds long")

def test_connectable_new():
    t1 = time.perf_counter()
    temp = smart_house.connectable_new("connectable1")
    assert temp["name"] == "connectable1" and temp["connected"] == False and temp["ip"] == None
    del temp
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_connectable_new took {duration:.6f} milliseconds long")


#testing of camera class
def test_camera_get_power_consumption_on(): #checks if powerconsumption is calculated correctly
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    result = smart_house.call(camera, "get_power_consumption")
    assert result == 500*10
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_camera_get_power_consumption_on took {duration:.6f} milliseconds long")

def test_camera_get_power_consumption_off(): #checks powerconsumption if camera is off
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(camera, "toggle_status")
    result = smart_house.call(camera, "get_power_consumption")
    assert result == 0
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_camera_get_power_consumption_off took {duration:.6f} milliseconds long")

def test_camera_description_includes_name_location_resolution_factor_ip_and_connection_status():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(camera, "connect", "2.2.2.2")
    desc = smart_house.call(camera, "describe_device")
    assert "2.2.2.2" in desc and "connected" in desc and "Camera1" in desc and "high" in desc and "Living Room" in desc
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_camera_description_includes_name_location_resolution_factor_ip_and_connection_status took {duration:.6f} milliseconds long")

def test_camera_new():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    assert camera["name"]=="Camera1" and camera["location"] == "Living Room" and camera["base_power"] == 500 and camera["status"] == "on" and camera["resolution_factor"] == 10
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_camera_new took {duration:.6f} milliseconds long")


# testing of light class
def test_light_get_power_consumption_on(): #checks if powerconsumption is calculated correctly
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    result = smart_house.call(light, "get_power_consumption")
    assert result == 300
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_light_get_power_consumption_on took {duration:.6f} milliseconds long")

def test_light_get_power_consumption_off(): #checks powerconsumption if camera is off
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(light, "toggle_status")
    result = smart_house.call(light, "get_power_consumption")
    assert result == 0
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_light_get_power_consumption_off took {duration:.6f} milliseconds long")

def test_light_description_includes_status_and_location_and_brightness():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    desc = smart_house.call(light, "describe_device")
    assert "on" in desc and "Bedroom" in desc and "100%" in desc
    tearDown(objs) 
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_light_description_includes_status_and_location_and_brightness took {duration:.6f} milliseconds long")

def test_light_new():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    assert light["name"]=="Light1" and light["location"] == "Bedroom" and light["base_power"] == 300 and light["status"] == "on" and light["brightness"] == 100
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_light_new took {duration:.6f} milliseconds long")


#testing of thermostat class
def test_thermostat_get_power_consumption_on(): #checks if powerconsumption is calculated correctly
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    result = smart_house.call(thermostat, "get_power_consumption")
    assert result == 400
    smart_house.call(thermostat, "set_target_temperature", 24)
    result = smart_house.call(thermostat, "get_power_consumption")
    assert result == 0
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_thermostat_get_power_consumption_on took {duration:.6f} milliseconds long")

def test_thermostat_get_power_consumption_off(): #checks powerconsumption if camera is off
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(thermostat, "toggle_status")
    result = smart_house.call(thermostat, "get_power_consumption")
    assert result == 0
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_thermostat_get_power_consumption_off took {duration:.6f} milliseconds long")

def test_thermostat_description_includes_status_and_location_target_temperature_and_room_temperature():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    desc = smart_house.call(thermostat, "describe_device")
    assert "on" in desc and "Bathroom" in desc and "20 degrees" in desc and "24 degree" in desc
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_thermostat_description_includes_status_and_location_target_temperature_and_room_temperature took {duration:.6f} milliseconds long") 

def test_thermostat_set_target_temperature():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(thermostat, "set_target_temperature", 30)
    assert thermostat["target_temperature"] == 30
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_thermostat_set_target_temperature took {duration:.6f} milliseconds long")

def test_thermostat_get_target_temperature():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    target = smart_house.call(thermostat, "get_target_temperature")
    assert target == 20
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_thermostat_get_target_temperature took {duration:.6f} milliseconds long")

def test_thermostat_new():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    assert thermostat["name"]=="Thermostat1" and thermostat["location"] == "Bathroom" and thermostat["base_power"] == 100 and thermostat["status"] == "on" and thermostat["room_temperature"] == 24 and thermostat["target_temperature"] == 20
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_thermostat_new took {duration:.6f} milliseconds long") 


#testing of management class
def test_management_add_devices():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(management_system, "add_devices", camera)
    assert len(management_system["devices"]) == 1
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_add_devices took {duration:.6f} milliseconds long")

def test_management_calculate_total_power_consumption():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    devices = [camera, light, thermostat]
    smart_house.call(management_system, "add_devices", devices)
    power = smart_house.call(management_system, "calculate_total_power_consumption")
    assert power == 5000+400+300
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_calculate_total_power_consumption took {duration:.6f} milliseconds long")

def test_management_filter_by_room(): #checks if management can differentiate between rooms
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(management_system, "add_devices", [camera, light])
    total_living_room = smart_house.call(management_system, "calculate_total_power_consumption", None, "Living Room")
    assert total_living_room == 5000
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_filter_by_room took {duration:.6f} milliseconds long")

def test_management_filter_by_type(): # checks if management can differentiate between types
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(management_system, "add_devices", [camera, light])
    total_living_room = smart_house.call(management_system, "calculate_total_power_consumption", "Camera", None)
    assert total_living_room == 5000
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_filter_by_type took {duration:.6f} milliseconds long")

def test_management_get_all_connected_devices():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(camera, "connect", "1.1.1.1")
    smart_house.call(thermostat, "connect", "1.1.1.1")
    smart_house.call(management_system, "add_devices", [camera, thermostat])
    connected = smart_house.call(management_system, "get_all_connected_devices", "1.1.1.1")
    assert "Camera1" in connected and "Thermostat1" in connected
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_get_all_connected_devices took {duration:.6f} milliseconds long")

def test_management_description_contains_device_names():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    smart_house.call(management_system, "add_devices", [camera, light, thermostat])
    desc = smart_house.call(management_system, "get_all_device_description")
    assert "Camera1" in desc and "Light1" in desc and "Thermostat1" in desc
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_description_contains_device_names took {duration:.6f} milliseconds long")

def test_management_new():
    t1 = time.perf_counter()
    camera, light, thermostat, management_system = setUp()
    objs = [camera, light, thermostat, management_system]
    assert management_system["name"]=="Manager" 
    tearDown(objs)
    t2 = time.perf_counter()
    duration = (t2 - t1)*1000
    print(f"test_management_new took {duration:.6f} milliseconds long")

#TestingEnvironment 
def setUp(): #create fresh testing data before each test
    camera = smart_house.camera_new("Camera1", "Living Room", 500, "on", 10)
    light = smart_house.light_new("Light1", "Bedroom", 300, "on", 100)
    thermostat = smart_house.thermostat_new("Thermostat1", "Bathroom", 100, "on", 24, 20)
    management_sytem = smart_house.SmartHouseManagement_new("Manager")
    return camera, light, thermostat, management_sytem

def tearDown(objs):
    #reset testing variables so there is no interference
    for i in objs:
        del i #remove from memory
    del objs

def TestEnv_new(name: str):
    if isinstance(name, str):
        return {
            "name": name,
            "_class": TestEnvironment
        }
    else: 
        raise ValueError("Wrong argument type(s)")
    
TestEnvironment = {
    "execute_tests": execute_tests,
    "setUp": setUp,
    "tearDown": tearDown,
    "_classname": "TestEnvironment",
    "_parent": None
}

#execution
#some vars to check if --verbose works
test_var = 1
test_tester_var = "hi"
testvariabletesttest = 123

if __name__ == "__main__": #when we run python test_smart_house.py ... in the console only this will be executed
    selection = None
    verbose = None
    for index, name in enumerate(sys.argv): #create tuples of all system commands in the list
        if name == "--select" and index+1 < len(sys.argv):
            selection = sys.argv[index+1] #select_pattern comes after the --select argument
        if name == "--verbose": #if --verbose was entered, we make it True
            verbose = True
    run_selected_tests(selection, verbose)
    
Test_Environment = TestEnv_new("MyTestingEnvironment") #delete
smart_house.call(Test_Environment, "execute_tests") #delete