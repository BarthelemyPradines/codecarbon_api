
import time
from dataclasses import asdict
from codecarbon import EmissionsTracker

# Global tracker
tracker = None


def start_tracker():
    global tracker
    if tracker is not None:
        print("⚠️ Tracker already running!")
        return
    
    tracker = EmissionsTracker()
    tracker.start()
    print("✅ Tracker started.")

    # Example "workload"
    print("🚀 Running some workload...")
    for i in range(5):
        x = [j**2 for j in range(10_000)]  # simulate computation
        time.sleep(0.5)
        print(f"Step {i+1} done.")

def stop_tracker():
    global tracker
    if tracker is None:
        print("⚠️ No tracker is running!")
        return

    tracker.stop()
    emissions_data = asdict(tracker.final_emissions_data)
    tracker = None
    print("🛑 Tracker stopped.")
    print("📊 Emissions data:")
    for k, v in emissions_data.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    start_tracker()
    stop_tracker()
