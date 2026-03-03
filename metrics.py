from database import SessionLocal
from models import Event, Worker, Workstation

def calculate_metrics():
    db = SessionLocal()

    events = db.query(Event).all()
    workers = db.query(Worker).all()
    workstations = db.query(Workstation).all()

    total_events = len(events)
    working_events = len([e for e in events if e.status == "working"])
    total_units = sum(e.product_count for e in events)

    utilization = (working_events / total_events) * 100 if total_events > 0 else 0

    # Worker metrics
    worker_data = []
    for worker in workers:
        worker_events = [e for e in events if e.worker_id == worker.id]
        worker_working = len([e for e in worker_events if e.status == "working"])
        worker_total = len(worker_events)
        worker_units = sum(e.product_count for e in worker_events)

        worker_util = (worker_working / worker_total) * 100 if worker_total > 0 else 0

        worker_data.append({
            "worker_name": worker.name,
            "utilization": round(worker_util, 2),
            "units": worker_units
        })

    # Workstation metrics
    workstation_data = []
    for ws in workstations:
        ws_workers = [w for w in workers if w.workstation_id == ws.id]
        ws_worker_ids = [w.id for w in ws_workers]
        ws_events = [e for e in events if e.worker_id in ws_worker_ids]

        ws_working = len([e for e in ws_events if e.status == "working"])
        ws_total = len(ws_events)
        ws_units = sum(e.product_count for e in ws_events)

        ws_util = (ws_working / ws_total) * 100 if ws_total > 0 else 0

        workstation_data.append({
            "workstation_name": ws.name,
            "utilization": round(ws_util, 2),
            "units": ws_units
        })

    return {
        "total_events": total_events,
        "utilization_percent": round(utilization, 2),
        "total_units_produced": total_units,
        "worker_metrics": worker_data,
        "workstation_metrics": workstation_data
    }