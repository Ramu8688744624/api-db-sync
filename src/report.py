import csv
import os

OUTPUT_DIR = "output"

#Write summary report to CSV
def write_summary(summary_data):
    file_path = os.path.join(OUTPUT_DIR,"summary.csv")
    
    with open(file_path,"w",newline="") as f:
        dt = csv.writer(f)
        dt.writerow(["Metric","Value"])
        
        for key,value in summary_data.items():
            dt.writerow([key,value])
def write_error_report(invalid_users):
    file_path = os.path.join(OUTPUT_DIR,"errors.csv")
    
    with open(file_path,"w",newline="") as f:
        dt = csv.writer(f)
        dt.writerow(["User Data","Error Reason"])
        
        for item in invalid_users:
            writer.writerow([item["user"], item["error"]])