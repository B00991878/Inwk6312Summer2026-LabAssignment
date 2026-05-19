from jinja2 import Environment, FileSystemLoader
import yaml
from netmiko import Netmiko
env = Environment(loader=FileSystemLoader("."))
template = env.get_template('lab-template.j2')
with open('lab-interface.yml', 'r') as f:
    inter_map = yaml.load(f, Loader=yaml.SafeLoader)
with open('lab-hosts.yml', 'r') as f:
    host_map = yaml.load(f, Loader=yaml.SafeLoader)
for key, value in host_map.items():
    # print(value)
    conf_data = inter_map[key]
    net_connect = Netmiko(**value)
    net_connect.config_mode()
    config = template.render(data=conf_data)
    res = net_connect.send_config_set(config.split('\n'))
    # print(inter_map[key])
    # print(config.split('\n'))
    print(res)
    print("=========================")
    net_connect.disconnect()
