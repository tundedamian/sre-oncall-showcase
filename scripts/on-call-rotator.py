#!/usr/bin/env python3
"""
on-call-rotator.py

A script to manage on-call rotations and generate schedules.
This demonstrates automation of on-call management practices.
"""

import json
import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass
from dateutil import rrule
from dateutil.parser import parse


@dataclass
class Engineer:
    name: str
    email: str
    phone: str
    timezone: str = "UTC"


@dataclass
class OnCallShift:
    engineer: Engineer
    start_time: datetime.datetime
    end_time: datetime.datetime
    role: str = "primary"


class OnCallScheduler:
    """Manages on-call scheduling and rotation."""
    
    def __init__(self):
        self.engineers: List[Engineer] = []
        self.schedule: List[OnCallShift] = []
    
    def add_engineer(self, engineer: Engineer):
        """Add an engineer to the on-call rotation."""
        self.engineers.append(engineer)
    
    def generate_weekly_rotation(self, start_date: datetime.date, num_weeks: int = 4) -> List[OnCallShift]:
        """Generate a weekly rotation for the given period."""
        if not self.engineers:
            raise ValueError("No engineers available for rotation")
        
        shifts = []
        current_date = start_date
        
        for week in range(num_weeks):
            # Determine which engineer is on-call for this week
            engineer_index = week % len(self.engineers)
            engineer = self.engineers[engineer_index]
            
            # Create shift from Monday 00:00 to next Monday 00:00
            week_start = current_date + datetime.timedelta(weeks=week)
            # Find the Monday of the current week
            monday = week_start + datetime.timedelta(days=(7 - week_start.weekday()) % 7)
            sunday = monday + datetime.timedelta(days=6)
            
            start_datetime = datetime.datetime.combine(monday, datetime.time.min)
            end_datetime = datetime.datetime.combine(sunday + datetime.timedelta(days=1), datetime.time.min)
            
            shift = OnCallShift(
                engineer=engineer,
                start_time=start_datetime,
                end_time=end_datetime,
                role="primary"
            )
            shifts.append(shift)
        
        return shifts
    
    def generate_schedule(self, start_date: datetime.date, end_date: datetime.date) -> List[OnCallShift]:
        """Generate on-call schedule between two dates."""
        total_weeks = ((end_date - start_date).days // 7) + 1
        return self.generate_weekly_rotation(start_date, total_weeks)
    
    def get_current_oncall(self) -> Optional[OnCallShift]:
        """Get the engineer currently on-call."""
        now = datetime.datetime.now()
        for shift in self.schedule:
            if shift.start_time <= now <= shift.end_time:
                return shift
        return None
    
    def get_next_oncall(self) -> Optional[OnCallShift]:
        """Get the next engineer scheduled for on-call."""
        now = datetime.datetime.now()
        future_shifts = [shift for shift in self.schedule if shift.start_time > now]
        if future_shifts:
            # Return the earliest future shift
            return min(future_shifts, key=lambda s: s.start_time)
        return None
    
    def export_schedule(self, filename: str):
        """Export the schedule to a JSON file."""
        schedule_data = []
        for shift in self.schedule:
            shift_data = {
                "engineer": {
                    "name": shift.engineer.name,
                    "email": shift.engineer.email,
                    "phone": shift.engineer.phone,
                    "timezone": shift.engineer.timezone
                },
                "start_time": shift.start_time.isoformat(),
                "end_time": shift.end_time.isoformat(),
                "role": shift.role
            }
            schedule_data.append(shift_data)
        
        with open(filename, 'w') as f:
            json.dump(schedule_data, f, indent=2)
    
    def import_schedule(self, filename: str):
        """Import schedule from a JSON file."""
        with open(filename, 'r') as f:
            schedule_data = json.load(f)
        
        self.schedule = []
        for shift_data in schedule_data:
            engineer = Engineer(
                name=shift_data["engineer"]["name"],
                email=shift_data["engineer"]["email"],
                phone=shift_data["engineer"]["phone"],
                timezone=shift_data["engineer"]["timezone"]
            )
            
            shift = OnCallShift(
                engineer=engineer,
                start_time=parse(shift_data["start_time"]),
                end_time=parse(shift_data["end_time"]),
                role=shift_data["role"]
            )
            self.schedule.append(shift)


def main():
    """Example usage of the on-call scheduler."""
    # Create scheduler
    scheduler = OnCallScheduler()
    
    # Add engineers to rotation
    engineers = [
        Engineer("Alice Johnson", "alice@example.com", "+1-555-0101", "America/Los_Angeles"),
        Engineer("Bob Smith", "bob@example.com", "+1-555-0102", "America/New_York"),
        Engineer("Carol Davis", "carol@example.com", "+1-555-0103", "Europe/London"),
        Engineer("David Wilson", "david@example.com", "+1-555-0104", "Asia/Tokyo")
    ]
    
    for engineer in engineers:
        scheduler.add_engineer(engineer)
    
    # Generate schedule for next 4 weeks
    start_date = datetime.date.today()
    scheduler.schedule = scheduler.generate_schedule(start_date, start_date + datetime.timedelta(weeks=4))
    
    # Show current and next on-call
    current = scheduler.get_current_oncall()
    if current:
        print(f"Current on-call: {current.engineer.name}")
    else:
        print("No current on-call engineer found")
    
    next_oncall = scheduler.get_next_oncall()
    if next_oncall:
        print(f"Next on-call: {next_oncall.engineer.name} starting {next_oncall.start_time.strftime('%Y-%m-%d')}")
    
    # Export schedule to JSON
    scheduler.export_schedule("oncall_schedule.json")
    print("Schedule exported to oncall_schedule.json")


if __name__ == "__main__":
    main()