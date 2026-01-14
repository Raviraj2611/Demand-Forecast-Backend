from fastapi import FastAPI
from typing import Optional
import pandas as pd
from sklearn.preprocessing import LabelEncoder
import seaborn as sns
import matplotlib.pyplot as plt

# Initialize the FastAPI app
app = FastAPI()

def calculation_logic(input1: str, input2: int):
    # Example logic: modify as needed
    output1 = input1 * 2  # Example: multiply input1 by 2
    output2 = input2 + 5  # Example: add 5 to input2
    data_1=pd.read_csv('McKesson_Large_Demand_Forecasting_Dataset.csv')
    data_2=pd.read_csv('daily_dataset_2023.csv')
    data_1.drop(columns=['product_id','region'], inplace=True)
    # data_1['date']=pd.to_datetime(data_1['date'])
    # data_2['date']=pd.to_datetime(data_1['date'])
    data_1['month_day'] = data_1['date'].str[5:10]
    data_2['month_day'] = data_2['date'].str[5:10]
    merged_df = pd.merge(data_1, data_2[['month_day', 'season']], 
                        on='month_day', 
                        how='left')
    merged_df['month_And_day_of_month'] = merged_df['month_day']
    merged_df['month_And_day'] = merged_df['date'].str[0:7]
    # print(merged_df['month_And_day'])

    merged_df['date']=pd.to_datetime(merged_df['date'])
    print(merged_df.columns)
    # print(merged_df['month_day'])
    merged_df['month_day']=merged_df['month_day'].str[3:5].astype(int)
    merged_df['day_of_week'] = merged_df['date'].dt.weekday        # 0=Monday, 6=Sunday
    merged_df['week_of_month'] = merged_df['date'].apply(lambda d: (d.day-1)//7 + 1)
    merged_df['month'] = merged_df['date'].dt.month
    merged_df['is_weekend'] = (merged_df['day_of_week'] >= 5).astype(int)
    merged_df['lag_1'] = merged_df['units_sold'].shift(1)   
    merged_df['lag_7'] = merged_df['units_sold'].shift(7)
    merged_df['roll_mean_7'] = merged_df['units_sold'].shift(1).rolling(7).mean()
    merged_df['roll_std_7']  = merged_df['units_sold'].shift(1).rolling(7).std()
    merged_df['roll_sum_30'] = merged_df['units_sold'].shift(1).rolling(30).sum()
    print(merged_df)
    merged_df.dropna(inplace=True)
    # missing_count = merged_df['units_sold'].isnull().sum()
    # print(missing_count)
    print(merged_df['roll_sum_30'].head(100))
    merged_df_label_encoded=merged_df.copy()
    merged_df_label_encoded['medicine_season'] = merged_df_label_encoded['product_name'].astype(str) + "_" + merged_df_label_encoded['season'].astype(str)
    merged_df_label_encoded['medicine_flu'] = merged_df_label_encoded['product_name'].astype(str) + "_" + merged_df_label_encoded['flu_alert_level'].astype(str)
    for col in ['product_name','category','flu_alert_level','season','medicine_season','medicine_flu']:
        if col in merged_df_label_encoded.columns:
            le = LabelEncoder()
            merged_df_label_encoded[col] = le.fit_transform(merged_df_label_encoded[col].astype(str))
            print("Mapping:", dict(zip(le.classes_, le.transform(le.classes_))))

    print(merged_df_label_encoded['month'].tail(100))
    print(merged_df_label_encoded['roll_sum_30'].head(30))
    print(merged_df_label_encoded['week_of_month'].tail(100))
    amoxicillin_averagedf = None
    atorvastatin_averagedf = pd.DataFrame()
    insuline_glargine_averagedf = pd.DataFrame()
    surgial_gloves_averagedf = pd.DataFrame()
    surgical_masks_averagedf = pd.DataFrame()
    new_dataset = merged_df_label_encoded.loc[merged_df_label_encoded['product_name'] == value, selected_columns]
    # prophet_dataset = merged_df.loc[merged_df['product_name'] == key, selected_columns_prophet]
    # print(prophet_dataset)
    # print(new_dataset.columns)
    
    # print(new_dataset[['date','month_And_day', 'week_of_month','week_of_month','units_sold']].head(20))
    # print(new_dataset.shape[0])
    # print(new_dataset.head(10))
    # average_df = new_dataset.groupby(['month_And_day', 'week_of_month'],as_index=False).mean()
    average_df = new_dataset.groupby(['month_And_day', 'week_of_month']).agg(
    {  'date': 'first', 'product_name': 'mean', 'category': 'mean', 'units_sold': 'mean', 'unit_price': 'mean',
       'market_trend_index': 'mean', 'is_holiday': 'mean', 'flu_alert_level': 'mean', 'economic_index': 'mean',
       'month_day': 'mean', 'season': 'mean', 'day_of_week': 'mean',  'month': 'mean',
       'is_weekend': 'mean', 'lag_1': 'mean', 'lag_7': 'mean', 'roll_mean_7': 'mean', 'roll_std_7': 'mean',
       'roll_sum_30': 'mean','medicine_season': 'mean','medicine_flu': 'mean'})
    print(average_df.head(20))
    print(average_df.dtypes)
    # print(average_df.columns)
    


    result_df = average_df.reset_index()
    if key == "Amoxicillin 500mg":
        amoxicillin_averagedf = result_df.copy()
        # print(amoxicillin_averagedf.columns)
    elif key == "Atorvastatin 20mg":
        atorvastatin_averagedf = result_df.copy()
    elif key == "Insulin Glargine 10ml":
        insuline_glargine_averagedf = result_df.copy()
    elif key == "Surgical Gloves Box":
        surgial_gloves_averagedf = result_df.copy()
    elif key == "Surgical Masks Box":
        surgical_masks_averagedf = result_df.copy()
    return output1, output2
# Define the GET route
@app.get("/process")
async def process_data(input1: str, input2: int):
    # Perform some operations (you can replace this with your logic)
    output1, output2 = calculation_logic(input1, input2)
    output2 = input2 + 5  # Example: add 5 to input2
    
    
    # Return the outputs as a dictionary (which FastAPI will return as JSON)
    return {"output1": output1, "output2": output2}