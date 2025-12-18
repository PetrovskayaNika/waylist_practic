import os
from datetime import datetime, timedelta
from io import StringIO
import csv

from flask import (Flask, render_template, request, redirect, url_for,
                   session, flash, Response)
from werkzeug.security import generate_password_hash, check_password_hash

from database import SessionLocal, engine, Base
from models import User, Vehicle, Trip

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret')

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def login_required(f):
    from functools import wraps

    @wraps(f)
    def wrapped(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)

    return wrapped


def role_required(role):
    from functools import wraps

    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            if session.get('role') != role:
                flash('Access denied')
                return redirect(url_for('index'))
            return f(*args, **kwargs)

        return wrapped

    return decorator


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form.get('role')
        db = next(get_db())
        user = db.query(User).filter_by(username=username, role=role).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            flash('Успешный вход')
            if user.role == 'driver':
                return redirect(url_for('driver_dashboard'))
            else:
                return redirect(url_for('dispatcher_dashboard'))
        flash('Неверные учетные данные')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/driver')
@login_required
@role_required('driver')
def driver_dashboard():
    db = next(get_db())
    user_id = session['user_id']
    trips = db.query(Trip).filter_by(driver_id=user_id).order_by(Trip.start_time.desc()).all()
    return render_template('driver_dashboard.html', trips=trips)


@app.route('/driver/create', methods=['GET', 'POST'])
@login_required
@role_required('driver')
def create_trip():
    db = next(get_db())
    vehicles = db.query(Vehicle).all()
    if request.method == 'POST':
        vehicle_id = int(request.form['vehicle_id'])
        start_odometer = float(request.form['start_odometer'])
        user_id = session['user_id']
        trip = Trip(driver_id=user_id, vehicle_id=vehicle_id,
                    start_odometer=start_odometer, status='open', start_time=datetime.utcnow())
        db.add(trip)
        db.commit()
        flash('Путевой лист создан')
        return redirect(url_for('driver_dashboard'))
    return render_template('create_trip.html', vehicles=vehicles)


@app.route('/driver/medcheck/<int:trip_id>', methods=['POST'])
@login_required
@role_required('driver')
def medcheck(trip_id):
    db = next(get_db())
    trip = db.query(Trip).filter_by(id=trip_id, driver_id=session['user_id']).first()
    if not trip:
        flash('Trip not found')
        return redirect(url_for('driver_dashboard'))
    trip.med_check = True
    db.commit()
    flash('Медосмотр отмечен')
    return redirect(url_for('driver_dashboard'))


@app.route('/driver/close/<int:trip_id>', methods=['GET', 'POST'])
@login_required
@role_required('driver')
def close_trip(trip_id):
    db = next(get_db())
    trip = db.query(Trip).filter_by(id=trip_id, driver_id=session['user_id']).first()
    if not trip:
        flash('Trip not found')
        return redirect(url_for('driver_dashboard'))
    if request.method == 'POST':
        end_odometer = float(request.form['end_odometer'])
        trip.end_odometer = end_odometer
        trip.end_time = datetime.utcnow()
        trip.status = 'closed'
        db.commit()
        flash('Путевой лист закрыт')
        return redirect(url_for('driver_dashboard'))
    return render_template('close_trip.html', trip=trip)


@app.route('/driver/history')
@login_required
@role_required('driver')
def driver_history():
    db = next(get_db())
    user_id = session['user_id']
    start = request.args.get('start')
    end = request.args.get('end')
    q = db.query(Trip).filter_by(driver_id=user_id)
    if start:
        q = q.filter(Trip.start_time >= start)
    if end:
        q = q.filter(Trip.start_time <= end)
    trips = q.order_by(Trip.start_time.desc()).all()
    return render_template('trips_list.html', trips=trips)


@app.route('/dispatcher')
@login_required
@role_required('dispatcher')
def dispatcher_dashboard():
    db = next(get_db())
    period = request.args.get('period', 'day')
    now = datetime.utcnow()
    if period == 'week':
        start = now - timedelta(days=7)
    else:
        start = datetime(now.year, now.month, now.day)
    q = db.query(Trip).filter(Trip.start_time >= start)
    driver = request.args.get('driver')
    vehicle = request.args.get('vehicle')
    status = request.args.get('status')
    if driver:
        q = q.filter(Trip.driver_id == int(driver))
    if vehicle:
        q = q.filter(Trip.vehicle_id == int(vehicle))
    if status:
        q = q.filter(Trip.status == status)
    trips = q.order_by(Trip.start_time.desc()).all()
    drivers = db.query(User).filter_by(role='driver').all()
    vehicles = db.query(Vehicle).all()
    total_count = len(trips)
    total_mileage = 0
    for t in trips:
        if t.end_odometer and t.start_odometer is not None:
            total_mileage += (t.end_odometer - t.start_odometer)

    return render_template('dispatcher_dashboard.html', trips=trips,
                           drivers=drivers, vehicles=vehicles,
                           total_count=total_count, total_mileage=total_mileage)


@app.route('/dispatcher/create', methods=['GET', 'POST'])
@login_required
@role_required('dispatcher')
def dispatcher_create_trip():
    db = next(get_db())
    drivers = db.query(User).filter_by(role='driver').all()
    vehicles = db.query(Vehicle).all()
    if request.method == 'POST':
        driver_id = int(request.form['driver_id'])
        vehicle_id = int(request.form['vehicle_id'])
        start_odometer = None
        if request.form.get('start_odometer'):
            try:
                start_odometer = float(request.form.get('start_odometer'))
            except ValueError:
                flash('Неверное значение километража')
                return redirect(url_for('dispatcher_create_trip'))
        trip = Trip(driver_id=driver_id, vehicle_id=vehicle_id,
                    start_odometer=start_odometer, status='open', start_time=datetime.utcnow())
        db.add(trip)
        db.commit()
        flash('Путевой лист создан')
        return redirect(url_for('dispatcher_dashboard'))
    return render_template('dispatcher_create.html', drivers=drivers, vehicles=vehicles)


@app.route('/dispatcher/export')
@login_required
@role_required('dispatcher')
def export_csv():
    db = next(get_db())
    q = db.query(Trip).order_by(Trip.start_time.desc()).all()
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['id', 'driver', 'vehicle', 'start', 'end', 'start_odometer', 'end_odometer', 'status', 'med_check'])
    for t in q:
        cw.writerow([
            t.id,
            t.driver.username if t.driver else '',
            t.vehicle.name if t.vehicle else '',
            t.start_time,
            t.end_time,
            t.start_odometer,
            t.end_odometer,
            t.status,
            t.med_check,
        ])
    output = si.getvalue()
    return Response(output, mimetype='text/csv', headers={
        'Content-Disposition': 'attachment;filename=trips.csv'
    })


def seed_data():
    db = next(get_db())
    if db.query(User).count() == 0:
        u1 = User(username='driver1', password_hash=generate_password_hash('pass'), role='driver')
        u2 = User(username='dispatcher', password_hash=generate_password_hash('pass'), role='dispatcher')
        db.add_all([u1, u2])
        db.commit()
    if db.query(Vehicle).count() == 0:
        v1 = Vehicle(name='Автомобиль A', reg_number='A111')
        v2 = Vehicle(name='Автомобиль B', reg_number='B222')
        db.add_all([v1, v2])
        db.commit()


if __name__ == '__main__':
    seed_data()
    app.run(debug=True)
