from dataclasses import dataclass, asdict
import json
from pathlib import Path

DATA_FILE = Path("requests_data.json")
VALID_STATUSES = ("Pending", "In Review", "Approved", "Rejected")


@dataclass
class ServiceRequest:
    request_id: str
    student_name: str
    service_name: str
    status: str = "Pending"


def load_requests() -> list[ServiceRequest]:
    if not DATA_FILE.exists():
        return []
    raw = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return [ServiceRequest(**item) for item in raw]


def save_requests(requests: list[ServiceRequest]) -> None:
    DATA_FILE.write_text(
        json.dumps([asdict(r) for r in requests], indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def prompt_non_empty(label: str) -> str:
    while True:
        value = input(f"{label}: ").strip()
        if value:
            return value
        print(f"Error: {label} cannot be empty. Please try again.")


def add_request(requests: list[ServiceRequest]) -> None:
    next_num = len(requests) + 1
    request_id = f"REQ-{next_num:03d}"
    student_name = prompt_non_empty("Student Name")
    service_name = prompt_non_empty("Service Name")

    req = ServiceRequest(
        request_id=request_id,
        student_name=student_name,
        service_name=service_name,
        status="Pending",
    )
    requests.append(req)
    save_requests(requests)
    print(f"Added successfully: {request_id} ({student_name} - {service_name} - Pending)")


def display_requests(requests: list[ServiceRequest]) -> None:
    if not requests:
        print("No service requests found.")
        return

    print("\n--- Service Requests ---")
    for req in requests:
        print(
            f"ID: {req.request_id} | Student: {req.student_name} | "
            f"Service: {req.service_name} | Status: {req.status}"
        )


def update_status(requests: list[ServiceRequest]) -> None:
    if not requests:
        print("No requests available to update.")
        return

    req_id = prompt_non_empty("Enter Request ID (e.g., REQ-001)").upper()
    target = next((r for r in requests if r.request_id == req_id), None)
    if not target:
        print(f"Request '{req_id}' not found.")
        return

    print("Available statuses:", ", ".join(VALID_STATUSES))
    new_status = input("New Status: ").strip().title()
    if new_status not in VALID_STATUSES:
        print("Invalid status. Update cancelled.")
        return

    target.status = new_status
    save_requests(requests)
    print(f"Updated {target.request_id} status to '{target.status}'.")


def main() -> None:
    requests = load_requests()
    while True:
        print("\n=== Student Service Request Tracker ===")
        print("1. Add a new service request")
        print("2. Display all service requests")
        print("3. Update the status of a request")
        print("4. Exit the program")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_request(requests)
        elif choice == "2":
            display_requests(requests)
        elif choice == "3":
            update_status(requests)
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()








    
