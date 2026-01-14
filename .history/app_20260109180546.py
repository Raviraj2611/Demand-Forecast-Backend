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
    
    return output1, output2
# Define the GET route
@app.get("/process")
async def process_data(input1: str, input2: int):
    # Perform some operations (you can replace this with your logic)
    output1, output2 = calculation_logic(input1, input2)
    output2 = input2 + 5  # Example: add 5 to input2
    
    
    # Return the outputs as a dictionary (which FastAPI will return as JSON)
    return {"output1": output1, "output2": output2}