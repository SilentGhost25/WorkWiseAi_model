from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from main import app, db, Employee, record_monthly_history

def run_monthly_recording():
    with app.app_context():
        employees = Employee.query.all()
        for e in employees:
            record_monthly_history(e)
        db.session.commit()
        print("✅ Monthly performance recorded:", datetime.utcnow())

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_monthly_recording, 'cron', day=1, hour=0, minute=5)
    scheduler.start()
