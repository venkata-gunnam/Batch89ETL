from dotenv import load_dotenv
import os
import boto3
from botocore.exceptions import ClientError

def get_secret():

    secret_name = "batch89"
    region_name = "us-west-2"

    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        # For a list of exceptions thrown, see
        # https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html
        raise e

    secret = get_secret_value_response['SecretString']
    return secret

source_bucket = "batch89-v2"
destination_bucket = "batch89-v2"
source_folder = "source/"
destination_folder = "destination/"
region = "us-east-1"
ENV = os.getenv('ENV')
if ENV == 'local':
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ENV_PATH = os.path.join(BASE_DIR, ".locl-env")
    load_dotenv(dotenv_path=ENV_PATH)
    # Database details
    user_name = os.getenv('user_name')
    password = os.getenv('password')
    host = os.getenv('host')
    database_name = os.getenv('database_name')
    port = os.getenv('port')
elif ENV == 'Dev':
    print('Load Details from secretmanager')
    secrets = get_secret()
    print(secrets)
    user_name = secrets['user_name']
    password = secrets['password']
    host = secrets['host']
    database_name = secrets['database_name']
    port = secrets['port']
