# URL Shortener API (Python + Flask + MySQL)

## A simple production-style URL shortener built using:
* Python
* Flask
* SQLAlchemy
* MySQL
* Postman

## Features

* Generate unique short URLs
* Redirect short URL → original URL
* Prevent duplicates
* URL validation
* REST API endpoints
* MySQL database integration
* Clean project structure

## Requirements
Flask
flask_sqlalchemy
mysql-connector-python

## Running the Server
python app.py

## API Endpoints
1. Shorten URL

`POST /shorten`

**Body:**
```
{
  "url": "https://www.google.com"
}
```

**Response:**
```
{
  "original_url": "https://www.google.com",
  "short_url": "http://localhost:5000/rBm8PF"
}
```
2. Redirect Short URL

`GET /<short_code>`

**Example:**

http://localhost:5000/rBm8PF


**Redirects to:**

https://www.google.com