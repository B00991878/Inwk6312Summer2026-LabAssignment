from jinja2 import Environment, FileSystemLoader
import yaml

ENV = Environment(loader=FileSystemLoader('.'))
template = ENV.get_template("lab1.j2")

with open("lab1.yml") as f:
    routers = yaml.load(f, Loader=yaml.SafeLoader)
config = template.render(routers = routers)
print(config)
with open("lab1.conf", mode='w') as f:
    f.write(config)

