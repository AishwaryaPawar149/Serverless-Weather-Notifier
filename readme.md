#  Serverless Weather Notification System

<div align="center">

![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white)
![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-FF4F8B?style=for-the-badge&logo=amazon&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AWS EventBridge](https://img.shields.io/badge/AWS-EventBridge-232F3E?style=for-the-badge&logo=amazon&logoColor=white)

**A simple yet powerful AWS Serverless Project that sends real-time weather notifications to your email using AWS Lambda, Amazon SNS, and the OpenWeather API.**

*Perfect for AWS beginners who want to understand how serverless architecture works with real-world data.*

</div>

---

##  Live Demo

<div align="center">
<img src="mail-by-sns.png" alt="Weather Email Notification" width="800"/>

*Real-time weather notification delivered straight to your inbox!*
</div>

---

##  Project Overview

This project checks the weather for a given city using the **OpenWeatherMap API**, extracts details like temperature, and sends them to your email using **Amazon SNS** (Simple Notification Service).

###  Learning Objectives

This hands-on project demonstrates how to:

-  Build and deploy a **Lambda function**
-  Use **Lambda Layers** to add Python libraries
-  Configure **SNS topics and subscriptions** for notifications
-  Automate Lambda execution using **EventBridge** (CloudWatch Scheduler)
-  Implement **IAM roles** for secure permission management

---

##  Features

| Feature | Description |
|---------|-------------|
|  **Real-time Weather** | Fetches live weather data from OpenWeather API |
|  **Email Alerts** | Sends temperature notifications via Amazon SNS |
|  **Fully Serverless** | No EC2 instances required - pay only for what you use |
|  **Automated Scheduling** | Can run automatically every day using EventBridge |
|  **Customizable** | Easy to modify city name or temperature conditions |
|  **Secure** | Uses IAM roles for permission management |

---

##  Architecture Diagram

### Simple Flow:

```
                                   ☁️  AWS CLOUD
    ┌─────────────────────────────────────────────────────────────────┐
    │                                                                   │
    │   ⏰ EventBridge          🔧 Lambda Function       📧 SNS Topic  │
    │   ┌──────────┐            ┌──────────────┐        ┌──────────┐  │
    │   │ Schedule │  triggers  │ Fetch Weather│ sends  │  Email   │  │
    │   │ (Daily)  │───────────▶│   + Publish  │───────▶│  Topic   │  │
    │   └──────────┘            └──────┬───────┘        └────┬─────┘  │
    │                                  │                      │         │
    └──────────────────────────────────┼──────────────────────┼─────────┘
                                       │                      │
                                       │                      │
                                       ▼                      ▼
                            🌤️ OpenWeather API        📬 Your Email
                            ┌──────────────────┐      ┌──────────────┐
                            │   Weather Data   │      │ Temperature  │
                            │   (JSON Response)│      │   Update!    │
                            └──────────────────┘      └──────────────┘
```

### Detailed Architecture:

```
┌────────────────────────────────────────────────────────────────────────┐
│                          AWS SERVERLESS ARCHITECTURE                    │
└────────────────────────────────────────────────────────────────────────┘

    1. TRIGGER                2. EXECUTE              3. NOTIFY
    
    EventBridge               AWS Lambda              Amazon SNS
    ┌─────────┐              ┌──────────┐            ┌──────────┐
    │  CRON   │              │  Python  │            │  Topic   │
    │ 0 6 * * │─────────────▶│  Script  │───────────▶│  Email   │
    │   ?  *  │              │          │            │  Send    │
    └─────────┘              └────┬─────┘            └────┬─────┘
                                  │                       │
    Every day at 6 AM             │                       │
                                  │                       │
                                  ▼                       ▼
                         ┌─────────────────┐    ┌─────────────────┐
                         │ OpenWeather API │    │  Subscriber     │
                         │                 │    │  (Your Email)   │
                         │ GET /weather    │    │                 │
                         │ ?q=Pune         │    │  ✉️ Received!   │
                         └─────────────────┘    └─────────────────┘
                         
                         Returns: 
                         { "temp": 25.61°C }


    🔐 IAM Role                📦 Lambda Layer
    ┌────────────┐            ┌──────────────┐
    │ Permissions│            │   requests   │
    │ SNS:Publish│            │   library    │
    └────────────┘            └──────────────┘
```

---

##  AWS Services Used

| Service | Purpose |
|---------|---------|
| **AWS Lambda** | Runs Python code to fetch weather data and publish SNS messages |
| **Amazon SNS** | Sends email notifications to subscribers |
| **Amazon EventBridge** | Triggers Lambda automatically at scheduled times *(Optional)* |
| **AWS CloudShell / CLI** | Used for deployment, creating layers, and managing AWS resources |
| **AWS IAM** | Provides necessary permissions for Lambda and SNS |

---

##  Setup Instructions

### Step 1️⃣ — Get your OpenWeather API key

1. Go to [https://openweathermap.org/api](https://openweathermap.org/api)
2. Sign up and copy your API key from your account dashboard
3. Keep it safe - you'll need it in Step 6

---

### Step 2️⃣ — Create an SNS Topic

1. Open **Amazon SNS Console**
2. Click **Create topic** → Choose **Standard**
3. Name it `weather-alerts`
4. After creation, note down the **Topic ARN**  
   *(e.g., `arn:aws:sns:ap-south-1:123456789012:weather-alerts`)*

---

### Step 3️⃣ — Subscribe your email to the topic

1. Go to your topic → **Create subscription**
2. **Protocol** → `Email`
3. **Endpoint** → enter your email (e.g., `youremail@example.com`)
4.  **Confirm the subscription** from your email inbox

---

### Step 4️⃣ — Create a Lambda Layer (with `requests` library)

Run these commands in **AWS CloudShell**:

```bash
# Create directory structure
mkdir weather-layer && cd weather-layer

# Install requests library
pip install requests -t python/

# Create zip file
zip -r requests-layer.zip python

# Publish layer to AWS
aws lambda publish-layer-version \
  --layer-name requests-layer \
  --description "Lambda layer with requests library" \
  --zip-file fileb://requests-layer.zip \
  --compatible-runtimes python3.12 \
  --region ap-south-1
```

 **Copy the Layer ARN** from the output.

---

### Step 5️⃣ — Create the Lambda Function

1. Go to **AWS Lambda Console** → **Create function**
2. Choose **Author from scratch**
3. **Runtime** → `Python 3.12`
4. **Function name** → `weatherNotifier`
5. Create an **Execution Role** with permissions for `SNS:Publish`
6. Add your **Layer** (created in Step 4)

---

### Step 6️⃣ — Add the Lambda Code

```python
import json
import requests
import boto3

def lambda_handler(event, context):
    # Configuration
    CITY = "Pune"
    API_KEY = "<YOUR_OPENWEATHER_API_KEY>"
    URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    # Fetch weather data
    response = requests.get(URL)
    data = response.json()
    
    # Extract temperature
    temp = data["main"]["temp"]
    message = f"🌡️ Current temperature in {CITY} is {temp}°C."
    
    # Send SNS notification
    sns = boto3.client('sns')
    topic_arn = "arn:aws:sns:ap-south-1:<YOUR_ACCOUNT_ID>:weather-alerts"
    
    sns.publish(
        TopicArn=topic_arn,
        Message=message,
        Subject=f"Temperature Update for {CITY}"
    )
    
    return {
        'statusCode': 200,
        'body': json.dumps(message)
    }
```

>  **Don't forget to replace:**
> - `<YOUR_OPENWEATHER_API_KEY>` with your actual API key
> - `<YOUR_ACCOUNT_ID>` with your AWS account ID

---

### Step 7️⃣ — Test Your Function

1. In the Lambda console → click **Test**
2. Choose **Create a new test event** → keep defaults
3. Run it! 
4. Check your email for a message like:

```
 Subject: Temperature Update for Pune
 Current temperature in Pune is 25.61°C.
```

---

### Step 8️⃣ — (Optional) Schedule it Daily

Use **Amazon EventBridge** (CloudWatch) to run automatically.

1. Go to **EventBridge** → **Create rule**
2. **Schedule expression**: `cron(0 6 * * ? *)` → runs every day at 6 AM UTC
3. **Target** → your Lambda function
4. Save and enable the rule

---

##  Example Output

### CloudWatch Logs:
```
START RequestId: abc-123-def
Current temperature in Pune is 25.61°C
Lambda executed successfully
Email sent via SNS topic
END RequestId: abc-123-def
```

### Email Received:
```
Subject:  Temperature Update for Pune
Message:  Current temperature in Pune is 25.61°C.
```

---

##  Troubleshooting

| Issue | Solution |
|-------|----------|
| `AuthorizationError: not authorized to perform SNS:Publish` | Add `SNS:Publish` permission to Lambda IAM role |
| Email not received | Make sure your SNS subscription is **Confirmed** |
| No temperature shown | Check if your API key is correct and not expired |
| `ModuleNotFoundError: No module named 'requests'` | Ensure Lambda Layer is properly attached |

---

##  API Reference

### OpenWeather API Endpoint:
```
https://api.openweathermap.org/data/2.5/weather?q=<CITY>&appid=<API_KEY>&units=metric
```

### Example Response:
```json
{
  "weather": [
    {
      "main": "Clear",
      "description": "clear sky"
    }
  ],
  "main": {
    "temp": 25.6,
    "feels_like": 26.1,
    "humidity": 78
  },
  "name": "Pune"
}
```

---

##  Future Enhancements

- [ ] Add conditional alerts (hot/cold thresholds)
- [ ] Store logs in **S3** for analytics
- [ ] Add **multiple city monitoring**
- [ ] Integrate **AWS QuickSight** for visualization
- [ ] Add weather condition descriptions (sunny, rainy, etc.)
- [ ] Create a web dashboard using **API Gateway + Lambda**
- [ ] Add SMS notifications using **SNS**

---

##  Author

<div align="center">

**Aishwarya Pawar**

[![GitHub](https://img.shields.io/badge/GitHub-Profile-181717?style=for-the-badge&logo=github)](https://github.com/AishwaryaPawar149)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:149aishwaryapawar@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](www.linkedin.com/in/aishwarya-pawar149)

</div>

---
<div align="center">

⭐ Star this repo if you found it helpful!

</div>