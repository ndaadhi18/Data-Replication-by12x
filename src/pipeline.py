import pandas as pd
import os
from src.loader import load_data
from src.processors import process_customer, process_loan, process_cases, process_payments, process_digital, process_activity


def merge_dfs(data_list: list, ignore_index=True):
    return pd.concat(data_list, ignore_index=ignore_index)

def save_files(final_customer_df, final_loan_df, final_payments_df, final_cases_df, final_activity_df, final_digital_df, month):
    PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(PROJECT_DIR, "data", "output", month)
    os.makedirs(output_dir, exist_ok=True)

    # 2. Save each table as CSV
    final_customer_df.to_csv(f"{output_dir}/CustomerMaster.csv", index=False)
    final_loan_df.to_csv(f"{output_dir}/LoanMaster.csv", index=False)
    final_payments_df.to_csv(f"{output_dir}/Payments.csv", index=False)
    final_cases_df.to_csv(f"{output_dir}/CaseAllocation.csv", index=False)
    final_activity_df.to_csv(f"{output_dir}/ActivityLog.csv", index=False)
    final_digital_df.to_csv(f"{output_dir}/Digital.csv", index=False)

    # 3. Optional: print confirmation
    print(f"Files saved for {month} at {output_dir}")


def run_pipeline(file_paths, months):
    for file , month in zip(file_paths, months):
        print(f"\n Processing {month}...")
        all_tables = load_data(file)

        customer_batches = []
        loan_batches = []
        cases_batches = []
        activity_batches = []
        payments_batches = []
        digital_batches = []

        customer_df = all_tables["CustomerMaster"]
        loan_df = all_tables["LoanMaster"]
        cases_df = all_tables["CaseAllocation"]
        activity_df = all_tables["ActivityLog"]
        payments_df = all_tables["Payments"]
        digital_df = all_tables["Digital"]

        for i in range(1, 12): # to scale by 12x
            new_batch1 = process_customer(customer_df, i)
            customer_batches.append(new_batch1)

            new_batch2 = process_loan(loan_df, customer_df, i)
            loan_batches.append(new_batch2)

            new_batch3 = process_payments(payments_df, loan_df, i)
            payments_batches.append(new_batch3)

            new_batch4 = process_cases(cases_df, loan_df, i)
            cases_batches.append(new_batch4)

            new_batch5 = process_activity(activity_df, loan_df, customer_df, i)
            activity_batches.append(new_batch5)

            new_batch6 = process_digital(digital_df, loan_df, customer_df, i)
            digital_batches.append(new_batch6)

        customers_list = [customer_df] + customer_batches
        final_customer_df = merge_dfs(customers_list)

        loan_list = [loan_df] + loan_batches
        final_loan_df = merge_dfs(loan_list)

        payments_list = [payments_df] + payments_batches
        final_payments_df = merge_dfs(payments_list)

        cases_list = [cases_df] + cases_batches
        final_cases_df = merge_dfs(cases_list)

        activity_list = [activity_df] + activity_batches
        final_activity_df = merge_dfs(activity_list)

        digital_list = [digital_df] + digital_batches
        final_digital_df = merge_dfs(digital_list)

        save_files(final_customer_df, final_loan_df, final_payments_df, final_cases_df, final_activity_df, final_digital_df, month)
        print("\n Scaling done successfully")

