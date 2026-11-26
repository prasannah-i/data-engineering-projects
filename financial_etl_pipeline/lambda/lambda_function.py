import json


def lambda_handler(event, context):

    print("========== FINANCIAL ETL LAMBDA ==========")

    print("Received S3 event:")
    print(json.dumps(event, indent=2))

    try:

        record = event["Records"][0]

        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]

        print(f"Bucket: {bucket}")
        print(f"File: {key}")

        if not key.endswith(".csv"):

            print("File is not CSV. Skipping.")

            return {
                "statusCode": 200,
                "body": json.dumps({
                    "message": "File skipped",
                    "file": key
                })
            }

        if "sales" in key.lower():

            dataset = "sales"

        elif "tax" in key.lower():

            dataset = "tax"

        else:

            dataset = "unknown"

        print(f"Dataset: {dataset}")

        print("Lambda validation successful.")

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "S3 event processed successfully",
                "bucket": bucket,
                "file": key,
                "dataset": dataset
            })
        }

    except Exception as e:

        print(f"ERROR: {str(e)}")

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }
