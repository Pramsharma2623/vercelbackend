from models import Worker, Workstation, Event
from database import SessionLocal
import random

def seed():
    db = SessionLocal()

    if db.query(Worker).count() > 0:
        return

    workstations = []
    for i in range(6):
        ws = Workstation(name=f"Station {i+1}")
        db.add(ws)
        workstations.append(ws)

    db.commit()

    for i in range(6):
        worker = Worker(name=f"Worker {i+1}", workstation_id=workstations[i].id)
        db.add(worker)

    db.commit()

    workers = db.query(Worker).all()

    for worker in workers:
        for _ in range(10):
            event = Event(
                worker_id=worker.id,
                status=random.choice(["working", "idle", "absent"]),
                product_count=random.randint(0, 5)
            )
            db.add(event)

    db.commit()
    db.close()