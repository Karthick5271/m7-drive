# AWS S3 Setup - Tamil Guide

## 📋 முதலில் தேவையானவை:
- Credit/Debit Card (Free tier-க்கு கூட வேண்டும், ஆனால் charge ஆகாது)
- Email ID
- Phone Number

---

## 🚀 Step 1: AWS Account உருவாக்குதல்

1. **Website-க்கு போங்கள்**: https://aws.amazon.com/
2. **"Create an AWS Account"** button-ஐ click செய்யுங்கள்
3. **Email மற்றும் Password** கொடுங்கள்
4. **Account name**: உங்கள் பெயர் அல்லது project name
5. **Verify email** - AWS email அனுப்பும், அதை verify செய்யுங்கள்
6. **Contact Information** நிரப்புங்கள்
7. **Credit Card Details** கொடுங்கள் (Free tier-க்கு charge ஆகாது)
8. **Phone Verification** செய்யுங்கள்
9. **Support Plan**: "Basic Support - Free" select செய்யுங்கள்

✅ Account ready!

---

## 🪣 Step 2: S3 Bucket உருவாக்குதல்

1. **AWS Console login** செய்யுங்கள்: https://console.aws.amazon.com/
2. மேலே **search bar**-ல் "S3" type செய்யுங்கள்
3. **"S3"** service-ஐ click செய்யுங்கள்
4. **"Create bucket"** orange button-ஐ click செய்யுங்கள்

### Bucket Settings:
```
Bucket name: m7-drive-storage-[உங்கள்-பெயர்]
  (Example: m7-drive-storage-ravi)
  
Region: Asia Pacific (Mumbai) ap-south-1

Block Public Access: 
  ✅ Block all public access (checked வைக்கவும்)

மற்ற settings: Default-ஏ விடுங்கள்
```

5. கீழே scroll செய்து **"Create bucket"** click செய்யுங்கள்

✅ Bucket ready!

---

## 🔑 Step 3: Access Keys எடுத்தல்

### IAM User உருவாக்குதல்:

1. Search bar-ல் **"IAM"** type செய்யுங்கள்
2. **IAM** service-ஐ click செய்யுங்கள்
3. Left side-ல் **"Users"** click செய்யுங்கள்
4. **"Create user"** button click செய்யுங்கள்

### User Details:
```
User name: m7-drive-user
```

5. **"Next"** click செய்யுங்கள்

### Permissions:
6. **"Attach policies directly"** select செய்யுங்கள்
7. Search box-ல் **"S3"** type செய்யுங்கள்
8. **"AmazonS3FullAccess"** checkbox tick செய்யுங்கள்
9. **"Next"** → **"Create user"** click செய்யுங்கள்

### Access Keys உருவாக்குதல்:
10. உருவாக்கிய user-ஐ click செய்யுங்கள்
11. **"Security credentials"** tab-க்கு போங்கள்
12. கீழே scroll செய்து **"Create access key"** click செய்யுங்கள்
13. **"Application running outside AWS"** select செய்யுங்கள்
14. **"Next"** → **"Create access key"** click செய்யுங்கள்

### 🔴 IMPORTANT - Keys-ஐ save செய்யுங்கள்:
```
Access Key ID: AKIA... (copy செய்யுங்கள்)
Secret Access Key: wJalr... (copy செய்யுங்கள்)
```

⚠️ **இந்த keys-ஐ safe-ஆ save செய்யுங்கள்! மறுபடியும் காட்டாது!**

15. **"Download .csv file"** click செய்து save செய்யுங்கள்

✅ Keys ready!

---

## ⚙️ Step 4: Project-ல் Configure செய்தல்

1. உங்கள் project folder-ல் **`.env`** file-ஐ திறக்கவும்

2. இந்த values-ஐ மாற்றவும்:

```env
# AWS Keys (உங்கள் keys paste செய்யுங்கள்)
AWS_ACCESS_KEY_ID=AKIA...உங்கள்_access_key
AWS_SECRET_ACCESS_KEY=wJalr...உங்கள்_secret_key
AWS_STORAGE_BUCKET_NAME=m7-drive-storage-ravi
AWS_S3_REGION_NAME=ap-south-1

# Storage Type-ஐ s3 என்று மாற்றவும்
STORAGE_TYPE=s3

# Secret Key (இதை மாற்ற வேண்டாம்)
SECRET_KEY=django-insecure-o5k0+z8hekx6k+ny)4v)^a%6+b1nxbk36@@9gm3i6)7ah!g2ko
```

3. File-ஐ **Save** செய்யுங்கள் (Ctrl+S)

✅ Configuration ready!

---

## 🔄 Step 5: Server Restart செய்தல்

1. Running server-ஐ நிறுத்துங்கள் (என்னிடம் சொல்லுங்கள்)
2. நான் restart செய்கிறேன்

---

## ✅ Step 6: Test செய்தல்

1. Browser-ல் http://127.0.0.1:8000/ திறக்கவும்
2. Login செய்யவும்
3. ஒரு file upload செய்யுங்கள்
4. AWS Console → S3 → உங்கள் bucket-க்கு போங்கள்
5. File அங்கே இருக்கா பாருங்கள்!

🎉 **Success! Files இப்போது AWS Cloud-ல் store ஆகும்!**

---

## 💰 Pricing (கட்டணம்)

### Free Tier (12 months):
- ✅ 5GB storage free
- ✅ 20,000 GET requests/month
- ✅ 2,000 PUT requests/month

### After Free Tier:
- 📦 Storage: ₹1.70 per GB per month
- 📤 Upload: ₹0.40 per 1000 requests
- 📥 Download: ₹0.70 per 1000 requests

**Example**: 10GB storage + normal usage = ~₹20-30/month

---

## 🔄 Local மற்றும் Cloud Switch செய்தல்

`.env` file-ல்:

```env
# Local storage (உங்கள் computer)
STORAGE_TYPE=local

# Cloud storage (AWS S3)
STORAGE_TYPE=s3
```

மாற்றிய பிறகு server restart செய்யணும்!

---

## ❓ Problems & Solutions

### Problem 1: "Unable to locate credentials"
**Solution**: 
- `.env` file-ல் keys சரியா இருக்கா check செய்யுங்கள்
- Server restart செய்யுங்கள்

### Problem 2: "Access Denied"
**Solution**:
- IAM user-க்கு S3FullAccess permission இருக்கா check செய்யுங்கள்
- Bucket name சரியா இருக்கா பாருங்கள்

### Problem 3: Files upload ஆகல
**Solution**:
- AWS Free Tier limit cross ஆகிருச்சா பாருங்கள்
- Region name சரியா இருக்கா check செய்யுங்கள்

---

## 🎯 Next Steps

இப்போது நீங்கள் செய்ய வேண்டியது:

1. ✅ AWS account create செய்யுங்கள்
2. ✅ S3 bucket உருவாக்குங்கள்
3. ✅ Access keys எடுங்கள்
4. ✅ `.env` file-ல் paste செய்யுங்கள்
5. ✅ `STORAGE_TYPE=s3` என்று மாற்றுங்கள்
6. ✅ என்னிடம் சொல்லுங்கள், நான் server restart செய்கிறேன்!

---

## 📞 Help வேண்டுமா?

எந்த step-லயும் problem வந்தா என்னிடம் கேளுங்கள்!

**Common Questions:**
- AWS account எப்படி create செய்யறது?
- Keys எங்கே கிடைக்கும்?
- Bucket name என்ன வைக்கறது?
- `.env` file எங்கே இருக்கு?

கேளுங்கள், நான் help செய்கிறேன்! 🚀
