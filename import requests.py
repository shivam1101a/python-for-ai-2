import requests

# Download a web page we use requests
response = requests.get("https://api.github.com")
# status code stores 200
print(response.status_code)  # Should print 200

"""shift enter for interactive session"""
""" use website to know how to install specific versions"""
