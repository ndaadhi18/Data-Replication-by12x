import pandas as pd

def load_data(file_path):
    df = pd.read_excel(file_path, sheet_name=None)

    unwanted_dfs = ['BranchMaster', 'ActivityFlow']

    for i in unwanted_dfs:
        df.pop(i, None)

    return df
