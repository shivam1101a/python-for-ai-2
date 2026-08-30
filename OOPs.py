"""Class"""


# class is blueprint
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed


class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color


# using blueprint we are creating an object/instance
# without instance we cannot use class
jerry = Dog(name="Jerry", breed="Labrador")

jerry.breed

""" self is used bcz we can create multiple instances"""


class Dog:
    def __init__(self, name):
        self.name = name  # self.name belongs to this specific dog


# Using positional argument
dog1 = Dog("Buddy")

# Using named argument (same result)
dog2 = Dog(name="Max")

# Each dog has its own name


""" using API in classes """


class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"


# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)
dev_config.max_tokens
# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)  # gpt-3.5-turbo
print(prod_config.model)  # gpt-4
print(prod_config.max_tokens)  # 1000
