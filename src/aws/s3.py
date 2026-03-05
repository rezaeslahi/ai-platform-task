import boto3
from mypy_boto3_s3 import S3Client
import logging
from pathlib import Path
SERVICE_BUCKET = "ai-platform"


s3_client:S3Client = boto3.client(
    "s3",
    region_name="us-east-1",
    aws_access_key_id="local_access_key",
    aws_secret_access_key="local_secret_key",
    endpoint_url="http://localhost:4566",
)


def creating_bucket()->None:
    global s3_client
    try:
        s3_client.head_bucket(Bucket=SERVICE_BUCKET)
        return
    except Exception as e:
        s3_client.create_bucket(Bucket=SERVICE_BUCKET) # CreateBucketConfiguration=[{"LocationConstraints":"us-east-1"}]

def uploading_file(file_path:Path,key:str)->None:
    s3_client.upload_file(Filename=str(file_path),Bucket=SERVICE_BUCKET,Key=key)
    

def download_file(file_path:Path,key:str):
    dest = file_path.parent
    dest.mkdir(exist_ok=True,parents=True)
    s3_client.download_file(Bucket=SERVICE_BUCKET,Key=key,Filename=str(file_path))

def list_keys(prefix:str)->list[str]:
    
    keys:list[str] = []
    global s3_client
    resp = s3_client.list_objects_v2(Bucket=SERVICE_BUCKET,Prefix=prefix)
    contents = resp.get("Contents",[])
    keys = [c["Key"] for c in contents]
    return keys

def delete_key(key:str):
    global s3_client
    s3_client.delete_object(Bucket=SERVICE_BUCKET,Key=key)
