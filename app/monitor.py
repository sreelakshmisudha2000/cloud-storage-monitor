import boto3
from config.config import BUCKET_NAME

s3 = boto3.client("s3")

def list_files():
    response = s3.list_objects_v2(Bucket=BUCKET_NAME)
    files = []

    if "Contents" in response:
        for obj in response["Contents"]:
            files.append(obj["Key"])
    return files
