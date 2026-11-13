import requests
import time

BASE_URL = "http://127.0.0.1:8000"

USER_ID = 1
VEHICLE_ID = 1
START_FUEL = 2.0

# Fake route (roughly 20–30 m between points)
ROUTE = [
    (15.364000, 75.124000),
    (15.364200, 75.124000),
    (15.364400, 75.124000),
    (15.364600, 75.124000),
    (15.364800, 75.124000),
]


def start_ride():
    response = requests.post(
        f"{BASE_URL}/rides/start",
        json={
            "user_id": USER_ID,
            "vehicle_id": VEHICLE_ID,
            "start_fuel": START_FUEL
        }
    )

    response.raise_for_status()
    ride_id = response.json()["ride_id"]

    print(f"\nRide Started! Ride ID = {ride_id}\n")

    return ride_id


def update_location(ride_id, lat, lon):
    response = requests.post(
        f"{BASE_URL}/rides/update_location",
        json={
            "ride_id": ride_id,
            "lat": lat,
            "lon": lon
        }
    )

    print(response.json())


def end_ride(ride_id):
    response = requests.post(
        f"{BASE_URL}/rides/end",
        json={
            "ride_id": ride_id
        }
    )

    print("\nRide Summary")
    print("-------------------------")
    print(response.json())


def main():
    ride_id = start_ride()

    for lat, lon in ROUTE:
        update_location(ride_id, lat, lon)
        time.sleep(1)

    end_ride(ride_id)


if __name__ == "__main__":
    main()