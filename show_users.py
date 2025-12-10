from database import SessionLocal
from models import User

db = SessionLocal()
users = db.query(User).all()
if not users:
    print('NO_USERS')
else:
    for u in users:
        print(u.id, u.username, u.role, u.password_hash)
    print('Total users:', len(users))
