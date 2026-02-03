import pandas as pd

# Load attendance data
data = pd.read_csv("attendance.csv")

# Calculate attendance percentage
data["Attendance_Percentage"] = (
    data["Classes_Attended"] / data["Total_Classes"]
) * 100

# Define risk criteria
def risk_level(percentage):
    if percentage < 60:
        return "High Risk"
    elif percentage < 75:
        return "Medium Risk"
    else:
        return "Safe"

# Apply risk analysis
data["Risk_Level"] = data["Attendance_Percentage"].apply(risk_level)

# Generate alerts for at-risk students
alerts = data[data["Risk_Level"] != "Safe"]

# Save report
data.to_csv("report.csv", index=False)

# Display summary
print("📊 ATTENDANCE ANALYSIS REPORT")
print(data)

print("\n⚠️ STUDENTS AT RISK")
print(alerts[["Student_Name", "Attendance_Percentage", "Risk_Level"]])
