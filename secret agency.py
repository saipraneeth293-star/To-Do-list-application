import os
from datetime import datetime

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.task_id_counter = 1
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def add_task(self, description, priority="Medium"):
        """Add a new task to the list"""
        task = {
            'id': self.task_id_counter,
            'description': description,
            'priority': priority,
            'completed': False,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.tasks.append(task)
        self.task_id_counter += 1
        print(f"\n✓ Task added successfully! [ID: {task['id']}]")
    
    def remove_task(self, task_id):
        """Remove a task by ID"""
        for task in self.tasks:
            if task['id'] == task_id:
                self.tasks.remove(task)
                print(f"\n✓ Task {task_id} removed successfully!")
                return
        print(f"\n✗ Task {task_id} not found!")
    
    def mark_completed(self, task_id):
        """Mark a task as completed"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                print(f"\n✓ Task {task_id} marked as completed! Great work, agent!")
                return
        print(f"\n✗ Task {task_id} not found!")
    
    def view_tasks(self, filter_type="all"):
        """Display all tasks with formatting"""
        if not self.tasks:
            print("\n📋 No tasks in the system. The agency is running smoothly!")
            return
        
        # Filter tasks
        if filter_type == "completed":
            filtered_tasks = [t for t in self.tasks if t['completed']]
            title = "COMPLETED MISSIONS"
        elif filter_type == "pending":
            filtered_tasks = [t for t in self.tasks if not t['completed']]
            title = "PENDING MISSIONS"
        else:
            filtered_tasks = self.tasks
            title = "ALL MISSIONS"
        
        if not filtered_tasks:
            print(f"\n📋 No {filter_type} tasks found.")
            return
        
        # Sort by priority
        priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
        sorted_tasks = sorted(filtered_tasks, key=lambda x: priority_order.get(x['priority'], 4))
        
        print(f"\n{'=' * 80}")
        print(f"🎯 {title}")
        print(f"{'=' * 80}")
        
        for task in sorted_tasks:
            status = "✓ DONE" if task['completed'] else "○ PENDING"
            priority_icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(task['priority'], "⚪")
            
            print(f"\nID: {task['id']} | {status} | {priority_icon} {task['priority']} Priority")
            print(f"Task: {task['description']}")
            print(f"Created: {task['created_at']}")
            print("-" * 80)
    
    def get_statistics(self):
        """Display task statistics"""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t['completed'])
        pending = total - completed
        
        print(f"\n{'=' * 80}")
        print("📊 AGENCY STATISTICS")
        print(f"{'=' * 80}")
        print(f"Total Missions: {total}")
        print(f"Completed: {completed}")
        print(f"Pending: {pending}")
        if total > 0:
            print(f"Completion Rate: {(completed/total)*100:.1f}%")
        print(f"{'=' * 80}")

def display_menu():
    """Display the main menu"""
    print("\n" + "=" * 80)
    print("🕵️  SECRET AGENCY TASK MANAGER")
    print("=" * 80)
    print("\n[1] Add New Mission")
    print("[2] Remove Mission")
    print("[3] Mark Mission as Completed")
    print("[4] View All Missions")
    print("[5] View Pending Missions")
    print("[6] View Completed Missions")
    print("[7] View Statistics")
    print("[8] Exit Program")
    print("\n" + "=" * 80)

def main():
    manager = TaskManager()
    
    print("\n🎉 Welcome to the Secret Agency Task Management System!")
    print("Your mission: Keep the agency running smoothly by managing all tasks.\n")
    input("Press Enter to begin...")
    
    while True:
        display_menu()
        choice = input("\n🎯 Enter your choice (1-8): ").strip()
        
        if choice == '1':
            print("\n--- ADD NEW MISSION ---")
            description = input("Mission description: ").strip()
            if description:
                print("\nPriority levels: High, Medium, Low")
                priority = input("Priority (press Enter for Medium): ").strip().capitalize()
                if priority not in ['High', 'Medium', 'Low']:
                    priority = 'Medium'
                manager.add_task(description, priority)
            else:
                print("\n✗ Mission description cannot be empty!")
        
        elif choice == '2':
            manager.view_tasks()
            try:
                task_id = int(input("\nEnter mission ID to remove: "))
                confirm = input(f"Are you sure you want to remove mission {task_id}? (y/n): ").lower()
                if confirm == 'y':
                    manager.remove_task(task_id)
            except ValueError:
                print("\n✗ Invalid ID! Please enter a number.")
        
        elif choice == '3':
            manager.view_tasks("pending")
            try:
                task_id = int(input("\nEnter mission ID to mark as completed: "))
                manager.mark_completed(task_id)
            except ValueError:
                print("\n✗ Invalid ID! Please enter a number.")
        
        elif choice == '4':
            manager.view_tasks("all")
        
        elif choice == '5':
            manager.view_tasks("pending")
        
        elif choice == '6':
            manager.view_tasks("completed")
        
        elif choice == '7':
            manager.get_statistics()
        
        elif choice == '8':
            print("\n" + "=" * 80)
            print("👋 Mission accomplished! Shutting down the system...")
            print("=" * 80)
            break
        
        else:
            print("\n✗ Invalid choice! Please select a number between 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()