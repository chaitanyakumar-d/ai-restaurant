import sys
import os
from pipeline_a_ingestion.ingest_data import ingest_data
from pipeline_b_planner.planner import run_planner
from pipeline_c_logistics.logistics import LogisticsLinker

def main():
    print("AI Restaurant Agent System")
    print("1. Ingest Data (Pipeline A)")
    print("2. Ask Planner Agent (Pipeline B)")
    print("3. Run Logistics Analysis (Pipeline C)")
    print("4. Exit")

    while True:
        choice = input("\nEnter your choice (1-4): ")

        if choice == '1':
            ingest_data()
        elif choice == '2':
            query = input("Enter your query: ")
            answer = run_planner(query)
            print(f"\nAgent Response:\n{answer}")
        elif choice == '3':
            linker = LogisticsLinker()
            linker.analyze_inventory()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
