repair_requests = []

def submit_request():
    requester = input("Enter requester name: ")
    issue = input("Describe the issue: ")
    repair_requests.append({
        "requester": requester,
        "issue": issue
    })
    print("Repair request submitted")

def view_requests():
    if not repair_requests:
        print("No repair requests found")
    else:
        for r in repair_requests:
            print("Requester:", r["requester"])
            print("Issue:", r["issue"])
            print("------------------")

def main():
    while True:
        print("1. Submit Repair Request")
        print("2. View Repair Requests")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            submit_request()
        elif choice == "2":
            view_requests()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

main()
