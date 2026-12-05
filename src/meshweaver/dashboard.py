
def show_dashboard():

    print("\n=== MeshWeaver Dashboard ===")

    print("Node      : node-a")
    print("Peers     : 9")
    print("CPU       : 10%")
    print("Memory    : 25%")

    print("===========================\n")

from datetime import datetime


class Dashboard:
    def __init__(self):
        self.node_status = "RUNNING"
        self.peer_count = 0
        self.active_tasks = 0
        self.completed_tasks = 0

    def update_peers(self, count):
        self.peer_count = count

    def update_tasks(self, active, completed):
        self.active_tasks = active
        self.completed_tasks = completed

    def get_status(self):
        return {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "node_status": self.node_status,
            "peer_count": self.peer_count,
            "active_tasks": self.active_tasks,
            "completed_tasks": self.completed_tasks,
        }

    def render(self):
        status = self.get_status()

        print("=" * 40)
        print("MeshWeaver Dashboard")
        print("=" * 40)
        print(f"Status          : {status['node_status']}")
        print(f"Peers           : {status['peer_count']}")
        print(f"Active Tasks    : {status['active_tasks']}")
        print(f"Completed Tasks : {status['completed_tasks']}")
        print(f"Updated         : {status['timestamp']}")
        print("=" * 40)