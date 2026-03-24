import json
import boto3
import hashlib
import os


region = os.environ.get('AWS_DEFAULT_REGION', 'eu-west-3')


s3 = boto3.client('s3', region_name=region)
kms = boto3.client('kms', region_name=region)

BUCKET_NAME = os.environ.get('BUCKET_NAME', 'secure-shortener-vault-bucket')
KMS_KEY_ID = os.environ.get('KMS_KEY_ID', 'alias/shortener-key')

def lambda_handler(event, context):
    try:
        http_method = event.get('httpMethod', 'POST')
        if http_method == 'POST':
            body = json.loads(event.get('body', '{}'))
            long_url = body.get('long_url')
            
            if not long_url:
                return {'statusCode': 400, 'body': json.dumps({'error': 'long_url manquant'})}
                
            short_id = hashlib.sha256(long_url.encode()).hexdigest()[:8]
            
            encrypted_url = kms.encrypt(
                KeyId=KMS_KEY_ID,
                Plaintext=long_url.encode()
            )['CiphertextBlob']
            
            s3.put_object(
                Bucket=BUCKET_NAME,
                Key=short_id,
                Body=encrypted_url,
                ServerSideEncryption='aws:kms',
                SSEKMSKeyId=KMS_KEY_ID
            )
            
            presigned_url = s3.generate_presigned_url(
                'get_object',
                Params={'Bucket': BUCKET_NAME, 'Key': short_id},
                ExpiresIn=900
            )
            
            return {
                'statusCode': 200,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'message': 'Lien sécurisé généré avec succès',
                    'short_id': short_id,
                    'secure_temporary_url': presigned_url,
                    'expires_in': '15 minutes'
                })
            }
    except Exception as e:
        print(f"[CRITICAL ERROR] {str(e)}")
        return {'statusCode': 500, 'body': json.dumps({'error': 'Erreur interne du serveur'})}
