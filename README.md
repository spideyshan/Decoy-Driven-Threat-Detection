# Decoy Driven Threat Hunting in Cloud Environment

## Overview

This project presents a proactive cloud security framework that uses deception technology and serverless computing to detect unauthorized access attempts in cloud environments.

A decoy Amazon S3 bucket acts as a honeypot resource. Any interaction with this bucket is treated as suspicious and automatically triggers a threat analysis pipeline. The system performs real-time monitoring, threat classification, alert generation, and dashboard visualization.

## Features

* Decoy S3 bucket deployment
* Real-time threat monitoring
* CloudTrail log collection
* Event-driven detection using EventBridge
* Automated analysis using AWS Lambda
* Dynamic threat severity classification
* Threat storage using DynamoDB
* SNS-based alert notifications
* REST API using API Gateway
* Real-time security dashboard
* Automated response support

## Architecture

Attacker
↓
Decoy S3 Bucket
↓
CloudTrail
↓
EventBridge
↓
AWS Lambda
↓
Threat Classification
↓
DynamoDB
↓
API Gateway
↓
Dashboard

## Technologies Used

* Amazon Web Services (AWS)
* Amazon S3
* AWS CloudTrail
* AWS Lambda
* Amazon EventBridge
* Amazon SNS
* Amazon DynamoDB
* Amazon API Gateway
* Python
* HTML
* CSS
* JavaScript

## Threat Detection Workflow

1. Attacker accesses decoy bucket.
2. CloudTrail records activity.
3. EventBridge detects relevant events.
4. Lambda function processes logs.
5. Severity is classified.
6. Alert is generated.
7. Threat data is stored.
8. Dashboard displays real-time information.

## Severity Levels

### Low

Single suspicious interaction.

### Medium

Repeated access attempts from the same source.

### High

Aggressive reconnaissance or continuous access activity.

## Results

The proposed system demonstrates:

* Early-stage reconnaissance detection
* Very low false positives
* Real-time visibility
* Scalable serverless architecture
* Cost-efficient deployment

## Future Enhancements

* Machine Learning-based threat detection
* Multi-cloud support
* Automated IP blocking
* SIEM integration
* Threat intelligence feeds

## Author

Shanmuga Nathan M

B.Tech Computer Science and Engineering (Cyber Security)

SRM Institute of Science and Technology
