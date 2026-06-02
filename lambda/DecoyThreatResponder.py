import json
import boto3
from datetime import datetime

# SNS Configuration
SNS_TOPIC_ARN = "arn:aws:sns:ap-south-1:195322291065:DecoyThreatAlerts"
sns = boto3.client("sns")

# DynamoDB Configuration
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ThreatActors')


def store_threat_profile(source_ip, user_agent, severity):
    """
    Stores attacker profile in DynamoDB
    """

    # Detect tool from user agent
    ua = user_agent.lower()

    if "s3scanner" in ua:
        tool = "S3 Scanner Tool"
    elif "curl" in ua:
        tool = "Scripted Tool"
    elif "bot" in ua:
        tool = "Automated Bot"
    else:
        tool = "Browser / Unknown"

    # Save to DynamoDB
    table.put_item(
        Item={
            "SourceIP": source_ip,
            "ToolDetected": tool,
            "Severity": severity,
            "LastSeen": datetime.utcnow().isoformat()
        }
    )


def lambda_handler(event, context):

    print("Event received:", json.dumps(event))

    detail = event.get("detail", {})
    source_ip = detail.get("sourceIPAddress", "Unknown")
    object_key = detail.get("requestParameters", {}).get("key", "Unknown")
    event_time = detail.get("eventTime", "Unknown")
    user_agent = detail.get("userAgent", "Unknown")

    # Simple severity logic
    if ".sql" in object_key.lower():
        severity = "HIGH"
    elif ".txt" in object_key.lower():
        severity = "MEDIUM"
    else:
        severity = "LOW"

    # Store attacker profile in DynamoDB
    store_threat_profile(source_ip, user_agent, severity)

    # Email alert message
    message = f"""
🚨 DECOY ACCESS DETECTED 🚨

Severity: {severity}

Source IP: {source_ip}
File Accessed: {object_key}
Time: {event_time}
User Agent: {user_agent}
"""

    # Send SNS alert
    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="Decoy S3 Threat Alert",
        Message=message
    )

    print("SNS Alert Sent & Profile Stored")

    return {"status": "alert_sent_and_profile_saved"}