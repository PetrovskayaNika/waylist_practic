from database import SessionLocal
from models import User
from werkzeug.security import check_password_hash

db = SessionLocal()
for username in ['driver1','dispatcher']:
    u = db.query(User).filter_by(username=username).first()
    if not u:
        print(username, 'NOT FOUND')
    else:
        ok = check_password_hash(u.password_hash, 'pass')
        print(username, 'found role=', u.role, 'check pass=', ok)
