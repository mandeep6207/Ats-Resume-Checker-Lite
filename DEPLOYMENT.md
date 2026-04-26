# Deployment Guide

This guide covers various deployment options for Smart Resume Score Analyzer.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Heroku Deployment](#heroku-deployment)
4. [AWS Deployment](#aws-deployment)
5. [Production Best Practices](#production-best-practices)

## Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py
```

## Docker Deployment

```bash
# Build image
docker build -t resume-analyzer:latest .

# Run container
docker run -p 5000:5000 resume-analyzer:latest

# Or use docker-compose
docker-compose up -d
```

## Heroku Deployment

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-app-name

# Add Procfile (already included)
# Deploy
git push heroku master

# View logs
heroku logs --tail
```

## AWS Deployment

### Using EC2

```bash
# SSH into instance
ssh -i key.pem ec2-user@instance-ip

# Install Python
sudo yum install python3 python3-pip

# Clone repo
git clone https://github.com/mandeep6207/Ats-Resume-Checker-Lite.git
cd Ats-Resume-Checker-Lite

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize EB application
eb init -p python-3.9 resume-analyzer

# Create environment
eb create resume-analyzer-env

# Deploy
eb deploy

# Open application
eb open
```

## Production Best Practices

### 1. Use Environment Variables
Create `.env` file with sensitive data:
```
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your-secret-key
```

### 2. Use WSGI Server
```bash
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app
```

### 3. Enable HTTPS
- Use SSL certificate
- Redirect HTTP to HTTPS
- Add security headers

### 4. Database Considerations
Consider adding database for storing analysis history:
```bash
pip install flask-sqlalchemy
```

### 5. Monitoring & Logging
```bash
pip install python-logging-loki  # For centralized logging
```

### 6. Performance Optimization
- Enable caching
- Use CDN for static files
- Implement rate limiting
- Monitor with tools like New Relic

### 7. Backup & Recovery
- Regular backups
- Disaster recovery plan
- Database replication

## Domain Configuration

To use custom domain:

### For Heroku
```
# Add custom domain
heroku domains:add www.yourdomain.com
```

### For AWS Route 53
- Create hosted zone
- Point domain to Elastic Load Balancer

## SSL Certificate

### Using Let's Encrypt (Free)
```bash
pip install certbot
certbot certonly --standalone -d yourdomain.com
```

## Monitoring Health

```bash
# Check application health
curl http://localhost:5000/api/health

# Monitor logs
tail -f logs/app.log

# Check resource usage
docker stats
```

## Troubleshooting

### High Memory Usage
- Use fewer gunicorn workers
- Enable caching
- Optimize code

### Slow Response Time
- Add database indexing
- Enable caching
- Use CDN

### File Upload Issues
- Check upload folder permissions
- Increase max file size if needed
- Ensure temp storage availability

## Scaling

### Horizontal Scaling
- Use load balancer
- Multiple application servers
- Shared storage for uploads

### Vertical Scaling
- Increase server resources
- Optimize code
- Use caching

---

For more information, see [README.md](README.md)
