import json
import boto3
import pandas as pd
# import requests
import io
from datetime import datetime

def lambda_handler(event, context):
    print('Hello world!')
    print(event)
    s3_client = boto3.client('s3', region_name='us-east-1')

    source_bucket = event['Records'][0]['s3']['bucket']['name']
    source_key = event['Records'][0]['s3']['object']['key']

    destination_bucket = event['Records'][0]['s3']['bucket']['name']
    destination_key = 'destination/'+source_key.split('/')[-1]

    # Read CSV from S3
    response = s3_client.get_object(Bucket=source_bucket, Key=source_key)
    content = response['Body'].read().decode('utf-8')
    df = pd.read_csv(io.StringIO(content))

    # Transform data: add processed_date column
    df['processed_date'] = datetime.now().strftime('%Y-%m-%d')

    # Convert DataFrame to CSV
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)

    # Upload back to S3
    s3_client.put_object(
        Bucket=destination_bucket,
        Key=destination_key,
        Body=csv_buffer.getvalue()
    )

    print("ETL process completed.")



    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "hello world",
            # "location": ip.text.replace("\n", "")
        }),
    }
