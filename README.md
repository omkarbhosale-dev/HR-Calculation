Assignment: Heart Rate Calculation from Raw IR Data

Objective
You are provided with a CSV file containing timestamped IR sensor data from a wearable device. Your task is to calculate heart rate for each reading and generate basic insights.

Dataset Details
The CSV file contains:

Timestamp in milliseconds
Date of recording
IR values
An empty column named calculated_hr where you will store the computed heart rate

Tasks

Data Loading and Cleaning
Load the CSV file using Python using pandas
Handle missing or invalid values such as nulls or zero IR readings
Heart Rate Calculation
Use the IR signal to calculate heart rate in BPM
Compute heart rate for each valid reading
Store the result in the calculated_hr column
Save the updated dataset back to a CSV file
Statistics
From the calculated_hr column compute:
Average heart rate
Minimum heart rate
Maximum heart rate

Print these values clearly

Wear Time Detection
Assume the device is worn when calculated_hr > 0
Calculate total wear time in minutes based on valid readings
Optional
Plot heart rate over time
Detect sudden spikes or drops
Identify patterns like rest vs active periods

Output Requirements

Python script or Jupyter Notebook
Clean and readable code with comments
Output CSV file with calculated_hr filled
Printed summary including average, min, max heart rate and total wear time

Goal
Focus on correctly extracting heart rate from IR data and interpreting it in a real world wearable context
