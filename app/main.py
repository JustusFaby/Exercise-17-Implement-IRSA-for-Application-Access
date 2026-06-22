import boto3
import uuid
import time
import os

def main():
    table_name = os.environ.get('DYNAMODB_TABLE', 'Exercise17Table')
    region = os.environ.get('AWS_REGION', 'us-east-1')

    print(f"Connecting to DynamoDB table {table_name} in {region}")
    
    # Boto3 will automatically use the WebIdentityToken credential provider
    # injected by the IRSA webhook into the pod environment.
    dynamodb = boto3.resource('dynamodb', region_name=region)
    table = dynamodb.Table(table_name)

    item_id = str(uuid.uuid4())

    try:
        # PutItem
        print(f"Putting item with id {item_id}")
        table.put_item(
            Item={
                'id': item_id,
                'status': 'created',
                'timestamp': str(time.time())
            }
        )
        print("PutItem successful")

        # GetItem
        print(f"Getting item with id {item_id}")
        response = table.get_item(
            Key={
                'id': item_id
            }
        )
        print("GetItem response:", response.get('Item'))

        # UpdateItem
        print(f"Updating item with id {item_id}")
        table.update_item(
            Key={
                'id': item_id
            },
            UpdateExpression="set #status = :s",
            ExpressionAttributeNames={
                '#status': 'status'
            },
            ExpressionAttributeValues={
                ':s': 'updated'
            }
        )
        print("UpdateItem successful")

        # GetItem again to verify update
        response = table.get_item(
            Key={
                'id': item_id
            }
        )
        print("Final GetItem response:", response.get('Item'))

    except Exception as e:
        print(f"Error executing DynamoDB operations: {e}")
        exit(1)

if __name__ == '__main__':
    main()
