import antigravity
def #df is your dataframe
df['column_name'] = df['column_name'].fillna(df['column_name'].mean().round(1), inplace=False)