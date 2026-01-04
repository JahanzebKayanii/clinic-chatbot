import json
import os
from datetime import datetime

SESSIONS_FILE = "sessions.json"

# Load existing sessions
if os.path.exists(SESSIONS_FILE):
    with open(SESSIONS_FILE, "r") as f:
        sessions = json.load(f)
else:
    sessions = {}

# Sample list of doctors
DOCTORS = ["General Practitioner", "Dentist", "Cardiologist", "Pediatrician"]

def save_sessions():
    with open(SESSIONS_FILE, "w") as f:
        json.dump(sessions, f, indent=4)

def book_appointment(patient_name):
    print("\nAvailable doctors:")
    for i, doc in enumerate(DOCTORS, start=1):
        print(f"{i}. {doc}")
    
    choice = input("Select a doctor by number: ")
    try:
        doctor = DOCTORS[int(choice)-1]
    except (IndexError, ValueError):
        print("Invalid selection.")
        return

    date_str = input("Enter appointment date (YYYY-MM-DD): ")
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    # Save appointment
    if patient_name not in sessions:
        sessions[patient_name] = []
    
    sessions[patient_name].append({"doctor": doctor, "date": date_str})
    save_sessions()
    print(f"Appointment booked with {doctor} on {date_str}!\n")

def view_appointments(patient_name):
    if patient_name not in sessions or not sessions[patient_name]:
        print("No appointments found.\n")
        return

    print("\nYour appointments:")
    for i, app in enumerate(sessions[patient_name], start=1):
        print(f"{i}. {app['doctor']} on {app['date']}")
    print("")

def main():
    print("Welcome to the Clinic Chatbot!")
    patient_name = input("What is your name? ")

    while True:
        print("\nOptions:")
        print("1. Book an appointment")
        print("2. View my appointments")
        print("3. Exit")

        choice = input("Select an option: ")
        if choice == "1":
            book_appointment(patient_name)
        elif choice == "2":
            view_appointments(patient_name)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
