# 🩸 BloodNodes Docker VPS Bot

Discord-based **Docker container VPS deploy bot** (UnixPaid-style).
- Per-user container
- SSH access with random port/password
- Plans (512MB / 1GB / 2GB)
- Admin deploy & delete
- Designed for VPS with Docker

## Commands
**User**
```
1deploy 512|1g|2g
1start
1stop
1delete
```
**Admin**
```
1admindeploy @user 1g
1admindelete @user
```

## Requirements
- Docker installed and running
- Python 3.10+

## Install
```bash
pip install -r requirements.txt
python bot.py
```

## Config
Edit `bot.py`:
- `TOKEN`
- `ADMIN_ID`
- `HOST_IP`