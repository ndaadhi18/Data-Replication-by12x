import numpy as np
import pandas as pd
from src.transformers import transform_id

def process_customer(df, i):
    """
    df: customer_df.
    i: ith batch for scaling.
    """
    df_copy = df.copy()
    offset = i * len(df)

    df_copy['CustomerID'] = df_copy['CustomerID'].apply(lambda x: transform_id(x, offset))

    return df_copy


def process_loan(loan_df, customer_df, i):
    loan_copy_df = loan_df.copy()

    loan_offset = i * len(loan_copy_df)
    customer_offset = i * len(customer_df)


    loan_copy_df['LoanID'] = loan_copy_df['LoanID'].apply(lambda x: transform_id(x, loan_offset))
    loan_copy_df['CustomerID'] = loan_copy_df['CustomerID'].apply(lambda x: transform_id(x, customer_offset))

    return loan_copy_df


def process_payments(payment_df, loan_df, i):
    payments_copy_df = payment_df.copy()
    loan_copy_df = loan_df.copy()

    payments_offset = i * len(payments_copy_df)
    loan_offset = i * len(loan_copy_df)

    payments_copy_df['PaymentID'] = payments_copy_df['PaymentID'].apply(lambda x: transform_id(x, payments_offset))
    payments_copy_df['LoanID'] = payments_copy_df['LoanID'].apply(lambda x: transform_id(x, loan_offset))

    return payments_copy_df


def process_activity(activity_df, loan_df, customer_df, i):
    activity_df_copy = activity_df.copy()

    activity_offset = i * len(activity_df_copy)
    loan_offset = i * len(loan_df)
    customer_offset = i * len(customer_df)

    activity_df_copy['AcitivityID'] = activity_df_copy['AcitivityID'].apply(lambda x: transform_id(x, activity_offset))
    activity_df_copy['LoanID'] = activity_df_copy['LoanID'].apply(lambda x: transform_id(x, loan_offset))
    activity_df_copy['CustomerID'] = activity_df_copy['CustomerID'].apply(lambda x: transform_id(x, customer_offset))

    return activity_df_copy

def process_cases(cases_df, loan_df, i):
    cases_df_copy = cases_df.copy()

    cases_offset = i * len(cases_df_copy)
    loan_offset = i * len(loan_df)

    cases_df_copy['CaseID'] = cases_df_copy['CaseID'] + cases_offset
    cases_df_copy['LoanID'] = cases_df_copy['LoanID'].apply(lambda x: transform_id(x, loan_offset))


    return cases_df_copy



def process_digital(digital_df, loan_df, customer_df, i):

    # 1. Copy dataframe
    digital_df_copy = digital_df.copy()

    # 2. Calculate:
    #    digital_offset
    digital_offset = i * len(digital_df_copy)
    #    loan_offset
    loan_offset = i* len(loan_df)
    #    customer_offset
    customer_offset = i * len(customer_df)

    # 3. Transform:
    #    DigitalID
    digital_df_copy['DigitalID'] = digital_df_copy['DigitalID'].apply(lambda x: transform_id(x, digital_offset))
    #    LoanID
    digital_df_copy['LoanID'] = digital_df_copy['LoanID'].apply(lambda x: transform_id(x, loan_offset))
    #    CustomerID
    digital_df_copy['CustomerID'] = digital_df_copy['CustomerID'].apply(lambda x: transform_id(x, customer_offset))

    # 5. Return
    return digital_df_copy

