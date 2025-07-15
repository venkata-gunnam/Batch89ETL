import os
from dotenv import load_dotenv
source_bucket = "batch89-v2"
destination_bucket = "batch89-v2"
source_folder = "source/"
destination_folder = "destination/"
region = "us-east-1"


load_dotenv()
# Database details
user_name = os.getenv('user_name')
password = os.getenv('password')
host = os.getenv('host')
database_name = os.getenv('database_name')
port = os.getenv('port')

