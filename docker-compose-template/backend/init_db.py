from base import Base, engine, User, SessionLocal

Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    users = [
        User(login='pavel', email='a@gmail.com'),
        User(login='yura', email='b@gmail.com')
    ]

    for user in users:
        existing = db.query(User).filter(User.login == user.login).first()
        if not existing:
            db.add(user)

    db.commit()

except Exception as e:
    print(f"Error: {e}")
    db.rollback()
finally:
    db.close()