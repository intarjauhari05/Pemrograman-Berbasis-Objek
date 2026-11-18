import os

stream = os.popen('pip list')
print(stream.read())
