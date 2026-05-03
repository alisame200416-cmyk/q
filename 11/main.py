from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json
import os

app = FastAPI(title="S.C.O.S System - Persistent V1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# اسم الملف الذي سنخزن فيه البيانات
DB_FILE = "database.json"

# دالة لتحميل البيانات من الملف عند تشغيل السيرفر
def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {}

# دالة لحفظ البيانات في الملف
def save_data(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f)

# تحميل البيانات المحفوظة سابقاً عند البداية
db_sensors = load_data()

class CampusSensor(BaseModel):
    name: str
    value: float
    location: str

@app.post("/update-sensor")
async def update_sensor(sensor: CampusSensor):
    db_sensors[sensor.name] = {"value": sensor.value, "location": sensor.location}
    save_data(db_sensors) # حفظ في الملف فوراً
    return {"status": "Saved Permanently", "sensor": sensor.name}

@app.get("/get-all-status")
def get_all_status():
    return db_sensors