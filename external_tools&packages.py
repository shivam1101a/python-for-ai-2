import datetime

today = datetime.date.today()
print(today)

""" use chatgpt for functions"""

import os

current_dir = os.getcwd()

import json

data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)

# imported because installed
import pandas as pd

from pydantic import BaseModel  # error bcz not installed or not in correct enviroment

""" creating requirements.txt file - run
    pip freeze to make requirement.txt file in
     project folder """

""" make requirements.txt and run cmd pip install -r requirements.txt
    to install packages for project
"""
