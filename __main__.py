"""An AWS Python Pulumi program"""

import pulumi
from pulumi_aws import s3

# Create an AWS resource (S3 Bucket) with Owner tag
bucket = s3.Bucket("my-bucket", tags={"Owner": "Isaac"})

# Export the name of the bucket
pulumi.export("bucket_name", bucket.id)
