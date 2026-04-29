import boto3
import json
import uuid
from datetime import datetime

import os
os.environ['AWS_ACCESS_KEY_ID'] = os.getenv('AWS_ACCESS_KEY_ID')
os.environ['AWS_SECRET_ACCESS_KEY'] = os.getenv('AWS_SECRET_ACCESS_KEY')
os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'

# Initialize S3 client
s3 = boto3.client('s3')
BUCKET_NAME = 'apex-raw-events-rivera01' # Replace with your bucket name

def generate_event():
    return {
        "event_id": str(uuid.uuid4()),
        "user_id": 101,
        "event_type": "login",
        "platform": "web",
        "timestamp": datetime.utcnow().isoformat()
    }

# Create 5 test events
events = [generate_event() for _ in range(5)]
file_content = "\n".join([json.dumps(e) for e in events])
file_name = f"events_{datetime.now().strftime('%Y%m%d%H%M%S')}.json"

s3.put_object(Bucket=BUCKET_NAME, Key=file_name, Body=file_content)
print(f"Successfully uploaded {file_name} to S3!")
