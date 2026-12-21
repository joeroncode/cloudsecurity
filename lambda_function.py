import boto3
import urllib.parse

s3 = boto3.client("s3")

def handler(event, context):
    for record in event["Records"]:
        src_bucket = record["s3"]["bucket"]["name"]
        key = urllib.parse.unquote_plus(record["s3"]["object"]["key"])

        response = s3.get_object(Bucket=src_bucket, Key=key)
        original_text = response["Body"].read().decode("utf-8")

        processed_text = original_text.upper()

        s3.put_object(
            Bucket="output-bucket",
            Key=f"processed-{key}",
            Body=processed_text.encode("utf-8")
        )
    return {"status": "success"}
