import json

def handler(event, context):
    """
    Version 1.0 of the Market Pricing API.
    """
    print("Executing V1 of the Pricing API...")
    
    response_body = {
        "status": "success",
        "version": "1.0",
        "message": "Market Data API is stable.",
        "data": {
            "BTC": 65000,
            "ETH": 3500
        }
    }
    
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response_body)
    }