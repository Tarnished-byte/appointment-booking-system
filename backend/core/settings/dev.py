from .base import *
import os

DEBUG =os.getenv("DEBUG", "False").lower() == "True"  # here false is default value if .env doesn;t have debug then it automatically assign false , == "True" is just if else condition that check if DEBIG value is true then it is true , else false

ALLOWED_HOSTS=[]

