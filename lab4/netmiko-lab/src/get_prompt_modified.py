from netmiko import Netmiko

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": "22",
        "secret": "cisco"
    }, 
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": "22",
        "secret": "cisco"
    }, 
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "port": "22",
        "secret": "cisco"
    }, 
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.104",
        "username": "student",
        "password": "Meilab123",
        "port": "22",
        "secret": "cisco"
    }
]
for index, device in enumerate(devices):
    net_connect = Netmiko(**device)
    print(f"R{index + 1} default prompt:{net_connect.find_prompt()}")
    
    net_connect.send_command_timing("disable")
    print(f"R{index + 1} Disable command:{net_connect.find_prompt()}")
    
    net_connect.enable()
    print(f"R{index + 1} Enable command:{net_connect.find_prompt()}")

