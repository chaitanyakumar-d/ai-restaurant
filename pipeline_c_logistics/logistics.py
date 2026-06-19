import pandas as pd
import os
import glob

DATA_DIR = "data"

class LogisticsLinker:
    def __init__(self):
        self.data_dir = DATA_DIR

    def analyze_inventory(self):
        """
        Example function to analyze inventory from Excel files.
        Assumes there might be an 'Inventory.xlsx' or similar structure.
        """
        excel_files = glob.glob(os.path.join(self.data_dir, "*.xlsx"))
        combined_df = pd.DataFrame()

        for file in excel_files:
            try:
                df = pd.read_excel(file)
                # Simple heuristic: if it has 'Item' and 'Quantity' columns, treat as inventory/invoice
                if 'Item' in df.columns and 'Quantity' in df.columns:
                    combined_df = pd.concat([combined_df, df], ignore_index=True)
            except Exception as e:
                print(f"Error reading {file}: {e}")

        if not combined_df.empty:
            print("\n--- Logistics Analysis ---")
            print("Total Items Tracked:", len(combined_df))
            if 'Cost' in combined_df.columns:
                 total_cost = combined_df['Cost'].sum()
                 print(f"Total Estimated Cost: ${total_cost:.2f}")
            
            # Example: Low stock alert (if 'Quantity' < 10)
            low_stock = combined_df[combined_df['Quantity'] < 10]
            if not low_stock.empty:
                print("\nLow Stock Alert:")
                print(low_stock[['Item', 'Quantity']])
            else:
                print("\nNo low stock items detected.")
        else:
            print("No inventory data found to analyze.")

    def calculate_restock_needs(self, threshold=10):
        """
        Identify items that need restocking.
        """
        # This is a placeholder for more complex logic connecting to suppliers, etc.
        pass

if __name__ == "__main__":
    logistics = LogisticsLinker()
    logistics.analyze_inventory()
