import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("serviceAccountKey.json")


firebase_admin.initialize_app(cred, {
    'databaseURL': "https://faceattenadance-default-rtdb.firebaseio.com/"
})

ref = db.reference('Students')

data = {
    "23456":
        {
            "name": "Dilruba",
            "major": "Acting",
            "starting_year": 2017,
            "total_attendance": 7,
            "standing": "G",
            "year": 4,
            "last_attendance_time": "2022-12-11 00:54:34"
        },
    "67891":
        {
            "name": "Lin Yusen",
            "major": "Robotics",
            "starting_year": 2021,
            "total_attendance": 12,
            "standing": "B",
            "year": 1,
            "last_attendance_time": "2022-12-11 00:54:34"
        },
    "12345":



        {
            "name": "Elon Musk",
            "major": "Physics",
            "starting_year": 2020,
            "total_attendance": 7,
            "standing": "G",
            "year": 2,
            "last_attendance_time": "2022-12-11 00:54:34"
        },
    "99999":
        {
            "name": "Rashi Gupta",
            "major": "CSE AI & DS",
            "starting_year": 2023,
            "total_attendance": 0,
            "standing": "A",
            "year": 3,
            "last_attendance_time": "2025-05-24 00:00:00"
        }
}

for key, value in data.items():
    ref.child(key).set(value)