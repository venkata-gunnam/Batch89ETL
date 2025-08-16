from dotenv import load_dotenv
import os
import boto3
import json
from botocore.exceptions import ClientError, BotoCoreError


def get_secret(secret_name="batch89", region_name="us-west-2"):
    """
    Fetch an AWS Secrets Manager secret and return it as a Python dict.
    Works for both SecretString (JSON) and SecretBinary.
    """
    client = boto3.client("secretsmanager", region_name=region_name)

    try:
        resp = client.get_secret_value(SecretId=secret_name)
    except (ClientError, BotoCoreError) as e:
        raise RuntimeError(f"Failed to get secret {secret_name!r}: {e}")

    # Prefer SecretString
    if "SecretString" in resp and resp["SecretString"]:
        try:
            return json.loads(resp["SecretString"])
        except json.JSONDecodeError:
            raise ValueError(
                f"SecretString for {secret_name!r} is not valid JSON. "
                "Store JSON like: "
                '{"user_name":"u","password":"p","host":"h","port":5432}'
            )

    # Fallback to SecretBinary
    if "SecretBinary" in resp and resp["SecretBinary"]:
        decoded = base64.b64decode(resp["SecretBinary"])
        try:
            return json.loads(decoded.decode("utf-8"))
        except json.JSONDecodeError:
            raise ValueError(
                f"SecretBinary for {secret_name!r} is not valid JSON after decoding."
            )

    raise RuntimeError(f"Secret {secret_name!r} had neither SecretString nor SecretBinary.")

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
