import holidays
import pandas as pd
import os

def generate_pl_holidays_csv(start_year, end_year, output_path):
    pl_holidays = holidays.PL(years=range(start_year, end_year + 1))
    
    data = []
    for date, name in pl_holidays.items():
        data.append({
            'Date': date,
            'HolidayName': name,
            'IsHoliday': True
        })
    
    df = pd.DataFrame(data)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date')
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"File saved to: {output_path}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    output_file = os.path.join(current_dir, 'config', 'polish_holidays.csv')
    
    generate_pl_holidays_csv(2020, 2030, output_file)