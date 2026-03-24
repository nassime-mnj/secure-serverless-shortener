import json
import os
import boto3
from moto import mock_aws

os.environ['AWS_ACCESS_KEY_ID'] = 'testing'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'testing'
os.environ['AWS_SECURITY_TOKEN'] = 'testing'
os.environ['AWS_SESSION_TOKEN'] = 'testing'
os.environ['AWS_DEFAULT_REGION'] = 'eu-west-3'

from lambda_function import lambda_handler

@mock_aws
def test_my_lambda():
    print("🛠️  Initialisation du faux environnement AWS (S3 & KMS)...")
    
    s3 = boto3.client('s3', region_name='eu-west-3')
    kms = boto3.client('kms', region_name='eu-west-3')

    bucket_name = 'secure-shortener-vault-bucket'
    s3.create_bucket(
        Bucket=bucket_name, 
        CreateBucketConfiguration={'LocationConstraint': 'eu-west-3'}
    )
    
    mock_key = kms.create_key(Description='Mock Key')
    kms.create_alias(
        AliasName='alias/shortener-key',
        TargetKeyId=mock_key['KeyMetadata']['KeyId']
    )

    print("🚀 Envoi de l'URL à sécuriser à la Lambda...")
    mock_event = {
        'httpMethod': 'POST',
        'body': json.dumps({'long_url': 'https://www.epita.fr/majeure-fisea-cloud'})
    }

    response = lambda_handler(mock_event, None)

    print("\n=== ✅ RÉSULTAT DU TEST ===")
    print(f"Status HTTP : {response['statusCode']}")
    print(f"Réponse JSON : \n{json.dumps(json.loads(response['body']), indent=2)}")

if __name__ == '__main__':
    test_my_lambda()