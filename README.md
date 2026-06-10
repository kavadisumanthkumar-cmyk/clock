# Alarm Clock CLI

A terminal alarm clock written in Python. No external dependencies — just Python 3.6+.

## Requirements

- Python 3.6 or higher
- No pip install needed

## Usage

```bash
# Add an alarm
python alarm.py set 07:30 "wake up"

# List all alarms
python alarm.py list

# Delete an alarm by ID
python alarm.py delete 1

# Start the clock
python alarm.py run
```

## How It Works

- Alarms are saved in `~/.alarms.json`
- `run` shows a live clock and checks every second
- When the time matches, it prints a banner and rings the terminal bell 5 times
- Each alarm fires only once per day

## Notes

- Time format is 24-hour (HH:MM)
- Label is optional — defaults to "alarm" if not provided
- Press `Ctrl+C` to stop the clock
- For audio bell, enable it in your terminal settings
