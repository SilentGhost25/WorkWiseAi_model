from apscheduler.schedulers.background import BackgroundScheduler

def start_scheduler(app):
    scheduler = BackgroundScheduler()

    @scheduler.scheduled_job('cron', day=1, hour=0, minute=5)
    def monthly_job():
        with app.app_context():
            from main import db, Employee, record_monthly_history
            employees = Employee.query.all()
            for e in employees:
                record_monthly_history(e)
            db.session.commit()
            print("✅ Monthly performance recorded.")

    scheduler.start()
