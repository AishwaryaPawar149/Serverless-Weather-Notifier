import json
import requests
import boto3


def lambda_handler(event, context):
CITY = "Pune"
API_KEY = "<YOUR_OPENWEATHER_API_KEY>"
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"


response = requests.get(URL)
data = response.json()


temp = data["main"]["temp"]
message = f"Today's temperature in {CITY} is {temp}°C"


sns = boto3.client('sns')
topic_arn = "arn:aws:sns:ap-south-1:<YOUR_ACCOUNT_ID>:weather-alerts"
sns.publish(
TopicArn=topic_arn,
Message=message,
Subject="🌦️ Weather Update"
)


return {
'statusCode': 200,
'body': json.dumps(message)
}