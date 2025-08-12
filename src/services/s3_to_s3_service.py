from src.abstracts.etl_abstract import ETlAbstract
import boto3
from src.commons import config
import pandas as pd
import io
from datetime import datetime

from src.utils.etl_log import logger


class S3ToS3(ETlAbstract):
    """
    A simple ETL class to read CSV data from an S3 bucket,
    add a 'processed_date' column, and write it to another S3 bucket.

    Attributes:
        s3_client (boto3.client): The Boto3 S3 client.
        source_bucket (str): Name of the source S3 bucket.
        source_key (str): Key (path) of the source object in S3.
        file_name (str): The file name extracted from the source key.
        destination_bucket (str): Name of the destination S3 bucket.
        destination_key (str): Path/prefix in the destination S3 bucket.
        df (pandas.DataFrame): The data frame holding the CSV data.
    """

    def __init__(self, event):
        logger.info("Initializing S3ToS3 ETL job")

        self.s3_client = boto3.client("s3", region_name=config.region) # create boto3 connection
        self.source_bucket = config.source_bucket
        self.source_key = event["Records"][0]["s3"]["object"]["key"]
        self.file_name = self.source_key.split("/")[-1]
        self.destination_bucket = config.destination_bucket
        self.destination_key = config.destination_folder
        self.df = None

        logger.info(f"Source bucket: {self.source_bucket}")
        logger.info(f"Source key: {self.source_key}")
        logger.info(f"Destination bucket: {self.destination_bucket}")
        logger.info(f"Destination folder/key: {self.destination_key}")

    def read(self):
        # Read the data from the s3 bucket
        logger.info("Starting read()")
        try:
            if config.source_folder not in self.source_key:
                logger.error("Invalid source folder in key")
                raise ValueError("Invalid source folder")

            logger.info(
                f"Reading object from s3://{self.source_bucket}/{self.source_key}"
            )
            response = self.s3_client.get_object(
                Bucket=self.source_bucket, Key=self.source_key
            )
            content = response["Body"].read().decode("utf-8")
            self.df = pd.read_csv(io.StringIO(content))
            logger.info(f"Read successful. DataFrame shape: {self.df.shape}")
        except Exception as e:
            logger.exception(f"Error in read() {e}")
            raise

    def transform(self):
        logger.info("Starting transform()")
        try:
            if self.df is None:
                logger.error("DataFrame is empty. Cannot transform.")
                raise ValueError("DataFrame is empty")
            self.df["processed_date"] = datetime.now().strftime("%Y-%m-%d")
            logger.info("Transformation successful. Column 'processed_date' added.")
        except Exception as e:
            logger.exception(f"Error in transform(){e}")
            raise

    def load(self):
        logger.info("Starting load()")
        try:
            csv_buffer = io.StringIO()
            self.df.to_csv(csv_buffer, index=False)

            destination_full_key = self.destination_key + self.file_name
            logger.info(
                f"Uploading transformed file to s3://{self.destination_bucket}/{destination_full_key}"
            )
            self.s3_client.put_object(
                Bucket=self.destination_bucket,
                Key=destination_full_key,
                Body=csv_buffer.getvalue(),
            )

            logger.info("Load successful. ETL process completed.")
        except Exception as e:
            logger.exception(f"Error in load(){e}")
            raise
