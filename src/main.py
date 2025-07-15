import json

from src.commons.config import user_name, password, host
from src.services.s3_to_s3_service import S3ToS3

def lambda_handler(event, _):
    # service = S3ToS3(event)
    # service.read()
    # service.transform()
    # service.load()
    print('user_name: ', user_name)
    print('password: ', password)
    print('host: ', host)
    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "message": "hello world",
                # "location": ip.text.replace("\n", "")
            }
        ),
    }
