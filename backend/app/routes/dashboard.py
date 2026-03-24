from fastapi import APIRouter
import random
from datetime import datetime

router = APIRouter()


# KPI cards
@router.get("/kpis")
def get_kpis():

    return {

        "threat_level": random.choice(["LOW","MEDIUM","HIGH"]),

        "attacks_detected": random.randint(20,120),

        "blocked_ips": random.randint(200,900),

        "model_confidence": f"{random.randint(80,98)}%"

    }



# chart data
@router.get("/charts")
def get_charts():

    return {

        "traffic":[random.randint(40,100) for _ in range(20)],

        "attacks":[random.randint(10,80) for _ in range(20)],

        "cpu":[random.randint(30,90) for _ in range(20)],

        "memory":[random.randint(20,70) for _ in range(20)]

    }



# recent events
@router.get("/events")
def get_events():

    types = ["SYN Flood","UDP Flood","Port Scan","Brute Force"]

    severity = ["LOW","MEDIUM","HIGH","CRITICAL"]

    return [

        {

            "type": random.choice(types),

            "src": f"{random.randint(10,255)}.{random.randint(1,255)}.x.x",

            "sev": random.choice(severity),

            "time": datetime.now().strftime("%H:%M:%S"),

            "col": "#ff2d55"

        }

        for _ in range(6)

    ]