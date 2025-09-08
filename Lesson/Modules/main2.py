import Packages
from Packages import module1, module2
from Packages.module1 import func1
from Packages.module2 import func2
import requests


print(Packages.module1.func1())
print(Packages.module2.func2())

print(func1())
print(func2())

response = requests.get("https://api.github.com")
print(response.status_code)