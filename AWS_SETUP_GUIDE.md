# AWS S3 Cloud Storage Setup Guide

## Step 1: Create AWS Account
1. Go to https://aws.amazon.com/
2. Click "Create an AWS Account"
3. Follow the registration process (Credit card required, but Free Tier available)

## Step 2: Create S3 Bucket
1. Login to AWS Console: https://console.aws.amazon.com/
2. Search for "S3" in the search bar
3. Click "Create bucket"
4. Enter bucket name (example: `m7-drive-storage`)
5. Select Region: `Asia Pacific (Mumbai) ap-south-1`
6. **Block Public Access**: Keep all checkboxes CHECKED (for security)
7. Click "Create bucket"

## Step 3: Create IAM User & Get Access Keys
1. Search for "IAM" in AWS Console
2. Click "Users" → "Add users"
3. Username: `m7-drive-user`
4. Select "Access key - Programmatic access"
5. Click "Next: Permissions"
6. Click "Attach existing policies directly"
7. Search and select: `AmazonS3FullAccess`
8. Click "Next" → "Create user"
9. **IMPORTANT**: Copy and save:
   - Access Key ID
   - Secret Access Key
   (You won't see the secret key again!)

## Step 4: Configure Your Project
1. Open `.env` file in your project
2. Replace the values:
```
AWS_ACCESS_KEY_ID=AKIA...your_key_here
AWS_SECRET_ACCESS_KEY=wJalr...your_secret_here
AWS_STORAGE_BUCKET_NAME=m7-drive-storage
AWS_S3_REGION_NAME=ap-south-1
STORAGE_TYPE=s3
```

## Step 5: Install Required Packages
```cmd
pip install -r requirements.txt
```

## Step 6: Restart Server
Stop the current server (Ctrl+C) and restart:
```cmd
python manage.py runserver
```

## Step 7: Test Upload
1. Go to http://127.0.0.1:8000/
2. Upload a file
3. Check your S3 bucket - file should appear there!

## Pricing (Free Tier)
- **Storage**: 5GB free for 12 months
- **Requests**: 20,000 GET requests, 2,000 PUT requests per month
- After free tier: ~$0.023 per GB per month

## Switch Between Local and Cloud
In `.env` file:
- `STORAGE_TYPE=local` → Files stored on your computer
- `STORAGE_TYPE=s3` → Files stored on AWS Cloud

## Security Notes
- Never commit `.env` file to Git
- Keep your AWS keys secret
- Use IAM user (not root account)
- Enable MFA on AWS account

## Troubleshooting
**Error: "Unable to locate credentials"**
- Check `.env` file has correct AWS keys
- Restart the server after changing `.env`

**Error: "Access Denied"**
- Check IAM user has S3 permissions
- Check bucket name is correct

**Files not uploading**
- Check AWS Free Tier limits
- Check bucket region matches `.env` setting

## Benefits of AWS S3
✅ Files accessible from anywhere
✅ Automatic backups
✅ 99.999999999% durability
✅ Scalable storage
✅ No server maintenance

## Tamil Instructions
1. AWS account உருவாக்கவும் (Free tier)
2. S3 bucket create செய்யவும்
3. IAM user மற்றும் access keys எடுக்கவும்
4. `.env` file-ல் keys paste செய்யவும்
5. `STORAGE_TYPE=s3` என்று மாற்றவும்
6. Server restart செய்யவும்

இப்போது files AWS cloud-ல் store ஆகும்! 🚀
