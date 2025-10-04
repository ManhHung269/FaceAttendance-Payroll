# Canada-Style Payroll System

This document describes the Canada-style payroll calculation system integrated into your face attendance system.

## Overview

The payroll system automatically calculates employee salaries based on attendance records using Canada-style payroll rules. It tracks daily working hours, applies overtime rates, deducts lunch breaks, and generates bi-weekly summaries.

## Features

### 1. Daily Logging
- Each employee has daily "time in" and "time out" records
- Format: `[date], [employee_id], [time_in], [time_out], [daily_hours], [daily_salary]`
- Daily salary is automatically calculated and appended to the log

### 2. Canada-Style Payroll Rules
- **Regular Pay**: CAD $20/hour, up to 40 hours per week
- **Overtime Pay**: Any hours above 40/week are CAD $30/hour (1.5x rate)
- **Lunch Break**: 0.5 hours deducted per day automatically
- **Pay Period**: Bi-weekly (14 days) summaries

### 3. Bi-Weekly Summary
- Automatically generated every 14 days
- Format: `SUMMARY: [start_date] - [end_date], [employee_id], [total_hours], [total_salary]`
- Appended directly to the same log file

## File Structure

```
face-attendance-system/
├── main.py                 # Main application (updated with payroll integration)
├── payroll_system.py       # Core payroll calculation classes
├── payroll_utils.py        # Utility functions for payroll management
├── test_payroll.py         # Test script demonstrating functionality
├── log.txt                 # Attendance and payroll log file
└── PAYROLL_README.md       # This documentation
```

## Usage

### Running the System

1. **Start the main application**:
   ```bash
   python main.py
   ```

2. **Use the face recognition system**:
   - Click "login" to record time in
   - Click "logout" to record time out
   - **Payroll information is automatically written to log.txt file**

### Log File Format

The system maintains a log file with both CSV data and human-readable payroll information:

**Daily Records (CSV format for data processing):**
```csv
2025-09-25,E001,09:00,17:30,8.0,160.0
2025-09-26,E001,09:15,17:00,7.25,145.0
```

**Human-readable Payroll Information:**
```
PAYROLL: ManhHung (E001) - 2025-09-25: 09:00 to 17:30 (8.0 hours worked, $160.00 earned)
PAYROLL: ManhHung (E001) - 2025-09-26: 09:15 to 17:00 (7.25 hours worked, $145.00 earned)
```

**Bi-Weekly Summaries:**
```csv
SUMMARY: 2025-09-25 - 2025-10-08,E001,80.5,1610.0
PAYROLL SUMMARY: ManhHung (E001) - Pay Period 2025-09-25 to 2025-10-08: Total 80.5 hours worked, $1610.00 earned
PAYROLL BREAKDOWN: Regular hours: 80 × $20.00 = $1600.00, Overtime hours: 0.5 × $30.00 = $15.00
```

### Example Calculation

For an employee working:
- **Week 1**: 5 days × 8 hours = 40 hours (regular rate)
- **Week 2**: 5 days × 9 hours = 45 hours (40 regular + 5 overtime)

**Calculation:**
- Regular hours: 40 × $20.00 = $800.00
- Overtime hours: 5 × $30.00 = $150.00
- **Total**: $950.00

## Configuration

The payroll system uses a `PayrollConfig` class for easy customization:

```python
config = PayrollConfig(
    regular_hourly_rate=20.0,    # CAD $20/hour
    overtime_multiplier=1.5,     # 1.5x for overtime
    overtime_threshold=40.0,     # hours per week
    lunch_break_hours=0.5,       # 0.5 hours deducted per day
    pay_period_days=14          # bi-weekly (14 days)
)
```

## Classes and Methods

### PayrollConfig
Configuration class for payroll rules:
- `regular_hourly_rate`: Regular hourly wage
- `overtime_multiplier`: Overtime rate multiplier (1.5 = 1.5x)
- `overtime_threshold`: Hours per week before overtime kicks in
- `lunch_break_hours`: Hours deducted for lunch break
- `pay_period_days`: Number of days in a pay period

### Employee
Represents an employee with attendance and payroll data:
- `employee_id`: Unique employee identifier
- `name`: Employee name
- `daily_records`: List of daily attendance records
- `weekly_hours`: Weekly hours tracking
- `add_daily_record()`: Add daily attendance and calculate salary
- `get_pay_period_summary()`: Get summary for a pay period

### PayrollCalculator
Main payroll calculation system:
- `process_attendance()`: Process attendance actions (in/out)
- `get_employee_summary()`: Get current summary for an employee
- `update_config()`: Update configuration and recalculate records

## Testing

Run the test script to verify functionality:

```bash
python test_payroll.py
```

This will:
1. Create a test employee
2. Simulate 2 weeks of attendance
3. Calculate payroll with overtime
4. Generate bi-weekly summary
5. Display results

## Utilities

### Payroll Utilities (`payroll_utils.py`)

**Convert Legacy Log:**
```python
from payroll_utils import convert_legacy_log_to_payroll_format
convert_legacy_log_to_payroll_format('log.txt', 'payroll_log.txt')
```

**Generate Report:**
```python
from payroll_utils import generate_payroll_report
generate_payroll_report('log.txt', '2025-09-01', '2025-09-30')
```

**Update Configuration:**
```python
from payroll_utils import update_payroll_config
update_payroll_config('log.txt', regular_hourly_rate=22.0)
```

## Integration with Existing System

The payroll system is fully integrated with your existing face attendance system:

1. **Backward Compatibility**: Existing attendance logs are automatically processed
2. **Seamless Integration**: No changes needed to existing face recognition workflow
3. **Real-time Processing**: Payroll calculations happen automatically on each attendance action
4. **UI Integration**: New "Payroll Summary" button in the main interface

## Key Features

### Automatic Processing
- Daily salary calculation on each logout
- Bi-weekly summary generation when 14 days are reached
- Overtime calculation based on weekly hours
- Lunch break deduction (0.5 hours per day)

### Flexible Configuration
- Easy to modify pay rates
- Adjustable overtime thresholds
- Configurable pay periods
- Customizable lunch break duration

### Data Persistence
- All records stored in CSV format
- Automatic backup of existing data
- Easy to export and analyze

### Error Handling
- Graceful handling of incomplete attendance records
- Validation of time entries
- Robust file I/O operations

## Troubleshooting

### Common Issues

1. **Incomplete Records**: If an employee only has "time in" but no "time out", the system waits for the complete record before calculating salary.

2. **Configuration Changes**: Use `update_config()` to modify payroll rules. This will recalculate all existing records with the new configuration.

3. **Legacy Data**: The system automatically processes existing attendance logs in the old format.

### Log File Issues

- **File Permissions**: Ensure the application has write permissions to the log file
- **File Format**: The system expects CSV format. Manual edits should maintain this structure
- **Backup**: Always backup your log file before making manual changes

## Future Enhancements

Potential improvements for the payroll system:

1. **Multiple Pay Rates**: Support for different hourly rates per employee
2. **Holiday Pay**: Special rates for holidays and weekends
3. **Tax Calculations**: Integration with Canadian tax calculations
4. **Export Features**: PDF reports, Excel exports
5. **Advanced Analytics**: Trends, overtime analysis, productivity metrics
6. **Multi-Location Support**: Different configurations for different locations

## Support

For issues or questions about the payroll system:

1. Check the test script output for expected behavior
2. Review the log file format and content
3. Verify configuration settings
4. Check file permissions and paths

The system is designed to be robust and self-contained, with comprehensive error handling and automatic data processing.
