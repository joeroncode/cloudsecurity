import time
import boto3

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test",
)

def test_s3_triggers_lambda():
    s3.put_object(Bucket="input-bucket", Key="hello.txt", Body=b"localstack ci works!")

    # Wait briefly for LocalStack to execute the Lambda trigger
    for _ in range(10):
        objs = s3.list_objects_v2(Bucket="output-bucket").get("Contents", [])
        if any(obj["Key"] == "processed-hello.txt" for obj in objs):
            break
        time.sleep(1)

    res = s3.get_object(Bucket="output-bucket", Key="processed-hello.txt")
    assert res["Body"].read().decode("utf-8") == "LOCALSTACK CI WORKS!"
