import pandas as pd
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks
import matplotlib.pyplot as plt
def main():


    input_file = "ir_dataset.csv"
    output_file = "updated_ir_with_hr.csv"

    df = pd.read_csv(input_file)
    calculated_hrs = []

   
    def butter_bandpass_filter(data, lowcut, highcut, fs, order=2):
        nyq = 0.5 * fs 
        low = lowcut / nyq
        high = highcut / nyq
        b, a = butter(order, [low, high], btype='band')
        return filtfilt(b, a, data)


    for idx, row in df.iterrows():
      
        try:
            time_ms = float(row['time_taken_ms'])
        except (ValueError, TypeError):
            calculated_hrs.append(0)
            continue
        
        if pd.isna(time_ms) or time_ms <= 0:
            calculated_hrs.append(0)
            continue
        
       
        signal_raw = pd.to_numeric(row.loc['s0':'s299'], errors='coerce').values
        
      
        signal = signal_raw[~pd.isna(signal_raw)]
        
        if len(signal) < 20 or np.all(signal == 0):
            calculated_hrs.append(0)
            continue
            
        fs = len(signal) / (time_ms / 1000.0)
        
        signal = signal - np.mean(signal)
        
        try:
            
            filtered_signal = butter_bandpass_filter(signal, 0.5, 3.0, fs, order=2)
            
            peaks, _ = find_peaks(filtered_signal, distance=fs/3.5)
            
            if len(peaks) > 1:
                peak_intervals = np.diff(peaks) / fs
                
                valid_intervals = peak_intervals[(peak_intervals > 0.25) & (peak_intervals < 2.0)]
                
                if len(valid_intervals) > 0:
                    mean_interval = np.mean(valid_intervals)
                    hr = 60.0 / mean_interval # Convert seconds between beats to Beats Per Minute
                    
                    if 30 <= hr <= 200:
                        calculated_hrs.append(round(hr, 2))
                    else:
                        calculated_hrs.append(0)
                else:
                    calculated_hrs.append(0)
            else:
                calculated_hrs.append(0)
                
        except Exception as e:
            calculated_hrs.append(0)

    df = df.copy()

    df['calculated_hr'] = calculated_hrs

    df.to_csv(output_file, index=False)
    print(f"Data processing complete. Saved to: '{output_file}'\n")

    valid_data = df[df['calculated_hr'] > 0]

    if not valid_data.empty:
        avg_hr = valid_data['calculated_hr'].mean()
        min_hr = valid_data['calculated_hr'].min()
        max_hr = valid_data['calculated_hr'].max()
        
        total_valid_time_ms = pd.to_numeric(valid_data['time_taken_ms'], errors='coerce').sum()
        wear_time_mins = total_valid_time_ms / 60000.0
    else:
        avg_hr = min_hr = max_hr = wear_time_mins = 0

# Average heart rate
# Minimum heart rate
# Maximum heart rate

    print("--- SUMMARY STATISTICS ---")
    print(f"Average Heart Rate : {avg_hr:.2f} BPM")
    print(f"Minimum Heart Rate : {min_hr} BPM")
    print(f"Maximum Heart Rate : {max_hr} BPM")
    print(f"Total Wear Time    : {wear_time_mins:.2f} minutes")
    print("--------------------------\n")

    if not valid_data.empty:
        df['datetime'] = pd.to_datetime(df['datetime'], errors='coerce')
        
        plot_data = df[df['calculated_hr'] > 0]

        plt.figure(figsize=(14, 6))
        
        plt.plot(plot_data['datetime'], plot_data['calculated_hr'], 
                marker='o', linestyle='-', markersize=3, alpha=0.8, color='#d62728', label='Heart Rate')

        plt.axhline(avg_hr, color='blue', linestyle='--', label=f'Avg HR ({avg_hr:.1f} BPM)')

        plt.title("Heart Rate Over Time (Wearable IR Data)", fontsize=14)
        plt.xlabel("Time", fontsize=12)
        plt.ylabel("Heart Rate (BPM)", fontsize=12)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()

        plot_filename = "heart_rate_analysis_plot.png"
        plt.savefig(plot_filename)
        print(f"Plot saved to: '{plot_filename}'")
    else:
        print("Not enough valid data")

if __name__ == "__main__":
    main()
