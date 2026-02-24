def student_management_system():
    # --- TASK 1: TO-DO LIST (Lists for Mutability) ---
    # Learning Outcome: Create, access, and update elements
    assignments = []

    print("--- Student To-Do List ---")
    while True:
        action = input("\Options: [1] Add [2] View [3] Complete [4] Remove [5] Next Section: ").strip()

        if action == '1':
            task = input("Enter assignment name: ")
            assignments.append({"task": task, "status": "Pending"})
        elif action == '2':
            for i, a in enumerate(assignments):
                print(f"{i}. [{a['status']}] {a['task']}")
        elif action == '3':
            idx = int(input("Enter index to mark completed: "))
            assignments[idx]["status"] = "Completed"
        elif action == '4':
            idx = int(input("Enter index to remove: "))
            assignments.pop(idx)
        elif action == '5':
            break

    # --- TASK 2: EXPENSE TRACKER (Tuples & List Comprehension) ---
    # Learning Outcome: Use tuples for fixed data [cite: 29]
    school_expenses = []  # Will store tuples: (item, amount, category)

    print("--- School Expense Tracker ---")
    while True:
        item = input("Enter item (or 'done'): ")
        if item.lower() == 'done': break

        amount = float(input("Amount: "))
        category = input("Category (Lunch/Transport/Books): ").capitalize()

        # Storing as an immutable tuple
        school_expenses.append((item, amount, category))

    # --- TASK 3: FILTERING (List Comprehensions) ---
    # Learning Outcome: Extract subsets of data
    threshold = 20.0

    # Filter expenses above a certain amount
    expensive_items = [ex for ex in school_expenses if ex[1] > threshold]

    # Filter by category (e.g., Lunch)
    lunch_only = [ex for ex in school_expenses if ex[2] == "Lunch"]

    print(f"\nExpenses over ${threshold}: {expensive_items}")
    print(f"Lunch Expenses: {lunch_only}")


if __name__ == "__main__":
    student_management_system()