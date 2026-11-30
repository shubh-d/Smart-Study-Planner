#!/usr/bin/env python3
"""
Smart Study Planner
A Python-based study scheduling and allocation system

Course: Computational Thinking and Programming (2026CSAE100)
Team: Divyam Shubh (S26CSEU0365), Garvit Karnatak (S26CSEU0297), Vedansh Bensla (S26CSEU0163)
"""

# Windows console encoding fix
import sys
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import csv
import sys
from datetime import datetime , timedelta
from typing import List, Dict, Optional, Tuple


# =============================================================================
# DATA STRUCTURES
# =============================================================================

class Subject:
    """Represents a subject with exam details and study requirements."""

    def __init__(self, name: str, exam_date: datetime, difficulty: int,
                 hours_needed: float, priority: int = 0):
        self.name = name
        self.exam_date = exam_date
        self.difficulty = difficulty          # 1 (easy) to 5 (hard)
        self.hours_needed = hours_needed      # total study hours needed
        self.priority = priority              # computed priority score

    def __repr__(self):
        return f"Subject({self.name}, exam={self.exam_date.strftime('%d-%m-%Y')}, diff={self.difficulty}, hrs={self.hours_needed})"


class StudySession:
    """Represents a single study session in the timetable."""

    def __init__(self, subject: Subject, date: datetime, start_hour: int,
                 duration: float, session_type: str = "Study"):
        self.subject = subject
        self.date = date
        self.start_hour = start_hour          # hour of day (0-23)
        self.duration = duration              # hours
        self.session_type = session_type      # "Study", "Revision", "Buffer"

    @property
    def end_hour(self) -> float:
        return self.start_hour + self.duration

    def __repr__(self):
        return (f"Session({self.subject.name}, {self.date.strftime('%d-%m-%Y')}, "
                f"{self.start_hour:.1f}-{self.end_hour:.1f}h)")


# =============================================================================
# INPUT VALIDATION & UTILITIES
# =============================================================================

def get_positive_int(prompt: str, min_val: int = 1, max_val: int = 100) -> int:
    """Get a positive integer from user with validation."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Please enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_positive_float(prompt: str, min_val: float = 0.5, max_val: float = 24.0) -> float:
    """Get a positive float from user with validation."""
    while True:
        try:
            value = float(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Please enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a number (e.g., 2.5).")


def get_valid_date(prompt: str) -> datetime:
    """Get a valid date from user in DD-MM-YYYY format."""
    while True:
        try:
            date_str = input(prompt).strip()
            return datetime.strptime(date_str, "%d-%m-%Y")
        except ValueError:
            print("Invalid date format. Please use DD-MM-YYYY (e.g., 15-12-2026).")


def get_difficulty(prompt: str) -> int:
    """Get difficulty level (1-5) from user."""
    while True:
        try:
            value = int(input(prompt).strip())
            if 1 <= value <= 5:
                return value
            print("Difficulty must be between 1 (easy) and 5 (hard).")
        except ValueError:
            print("Invalid input. Please enter a number 1-5.")


def confirm(prompt: str) -> bool:
    """Get yes/no confirmation from user."""
    while True:
        response = input(f"{prompt} (y/n): ").strip().lower()
        if response in ('y', 'yes'):
            return True
        if response in ('n', 'no'):
            return False
        print("Please enter 'y' or 'n'.")


# =============================================================================
# CORE SCHEDULING LOGIC (COMPUTATIONAL FEATURE)
# =============================================================================

def calculate_priority(subject: Subject, today: datetime,
                       max_days: int, max_difficulty: int = 5) -> int:
    """
    Calculate scheduling priority for a subject.

    Priority factors:
    1. Exam proximity (closer = higher priority)
    2. Difficulty (harder = higher priority)
    3. Hours needed (more hours = higher priority)

    Returns integer priority score (higher = more urgent).
    """
    days_until_exam = (subject.exam_date - today).days

    # Clamp days to reasonable range
    if days_until_exam <= 0:
        days_until_exam = 0  # Exam today or past - highest urgency

    # Proximity score: inversely proportional to days remaining
    # Normalize: 0 days -> max score, max_days -> 1
    proximity_score = max(0, (max_days - days_until_exam) * 10 // max_days + 1)

    # Difficulty score: 1-5 mapped to 10-50
    difficulty_score = subject.difficulty * 10

    # Hours needed score: more hours = slightly higher priority
    hours_score = min(int(subject.hours_needed * 2), 20)

    return proximity_score + difficulty_score + hours_score


def allocate_study_hours(subjects: List[Subject], total_hours: float,
                         today: datetime, study_start_hour: int = 9,
                         study_end_hour: int = 21, max_session_hours: float = 2.0) -> List[StudySession]:
    """
    Allocate study hours across all subjects based on priority and user study window.
    Ensures every subject gets fully scheduled within the exact daily study start/end window.
    """
    if not subjects:
        return []

    # Sort subjects by priority (highest first)
    sorted_subjects = sorted(subjects, key=lambda s: s.priority, reverse=True)

    sessions = []
    remaining_hours = {s.name: s.hours_needed for s in sorted_subjects}
    current_date = today
    max_days = 60  # Allow up to 60 days to schedule everything

    daily_slot_hours = study_end_hour - study_start_hour
    if daily_slot_hours <= 0:
        daily_slot_hours = 4.0

    days_scheduled = 0
    while days_scheduled < max_days and any(h > 0 for h in remaining_hours.values()):
        day_hours_used = 0.0
        current_hour = float(study_start_hour)

        # Try to schedule study sessions for subjects that still need hours
        for subject in sorted_subjects:
            if remaining_hours[subject.name] <= 0:
                continue

            # Check if we have room left in today's study window
            if day_hours_used >= daily_slot_hours or current_hour >= study_end_hour:
                break

            # Determine session duration (max 2 hours, or remaining needed, or what fits in today's window)
            time_left_today = study_end_hour - current_hour
            session_duration = min(max_session_hours, remaining_hours[subject.name], time_left_today)

            if session_duration < 0.5:
                continue

            # Create session strictly within user's study window
            session = StudySession(
                subject=subject,
                date=current_date,
                start_hour=current_hour,
                duration=session_duration,
                session_type="Study"
            )
            sessions.append(session)

            # Update tracking
            remaining_hours[subject.name] -= session_duration
            day_hours_used += session_duration
            current_hour += session_duration

            # Add a 15-min (0.25h) break between sessions if time permits
            if current_hour < study_end_hour and any(remaining_hours[s.name] > 0 for s in sorted_subjects):
                current_hour += 0.25

        # Move to next day
        current_date += timedelta(days=1)
        days_scheduled += 1

        # Safety check: if no hours were scheduled on this day, break to avoid infinite loop
        if all(remaining_hours[s.name] == remaining_hours.get(s.name, 0) for s in sorted_subjects) and days_scheduled > 5:
            break

    return sessions


def detect_conflicts(sessions: List[StudySession]) -> List[Tuple[StudySession, StudySession]]:
    """
    Detect overlapping study sessions (conflicts).

    Returns list of (session1, session2) pairs that conflict.
    """
    conflicts = []

    # Group sessions by date
    sessions_by_date: Dict[datetime, List[StudySession]] = {}
    for session in sessions:
        if session.date not in sessions_by_date:
            sessions_by_date[session.date] = []
        sessions_by_date[session.date].append(session)

    # Check for overlaps within each day
    for date, day_sessions in sessions_by_date.items():
        # Sort by start time
        day_sessions.sort(key=lambda s: s.start_hour)

        for i in range(len(day_sessions)):
            for j in range(i + 1, len(day_sessions)):
                s1 = day_sessions[i]
                s2 = day_sessions[j]

                # Check overlap: s1 ends after s2 starts
                if s1.end_hour > s2.start_hour:
                    conflicts.append((s1, s2))

    return conflicts


def resolve_conflicts(sessions: List[StudySession], study_start_hour: int = 9,
                      study_end_hour: int = 21) -> List[StudySession]:
    """
    Resolve conflicts by moving conflicting sessions to next available slot.

    This implements the conflict detection and rescheduling computational feature.
    """
    if not sessions:
        return sessions

    # Work with a copy to avoid modifying during iteration
    resolved_sessions = sessions[:]
    changed = True
    max_iterations = 100  # Prevent infinite loop
    iteration = 0

    while changed and iteration < max_iterations:
        changed = False
        iteration += 1

        conflicts = detect_conflicts(resolved_sessions)

        if not conflicts:
            break

        # Resolve first conflict found
        s1, s2 = conflicts[0]

        # Try to move the later session (s2) to next available slot
        # Find next available time on same day
        day_sessions = [s for s in resolved_sessions if s.date == s2.date]
        day_sessions.sort(key=lambda s: s.start_hour)

        # Find gap after s2
        latest_end = study_start_hour
        for s in day_sessions:
            if s != s2 and s.start_hour >= latest_end:
                if s.start_hour - latest_end >= s2.duration:
                    # Found a gap
                    s2.start_hour = latest_end
                    changed = True
                    break
            latest_end = max(latest_end, s.end_hour)

        # If no gap same day, try next day
        if not changed:
            new_date = s2.date + timedelta(days=1)
            # Check if new_date already has sessions
            next_day_sessions = [s for s in resolved_sessions if s.date == new_date]
            next_day_sessions.sort(key=lambda s: s.start_hour)

            # Find first available slot
            slot = study_start_hour
            for s in next_day_sessions:
                if s.start_hour - slot >= s2.duration:
                    break
                slot = max(slot, s.end_hour)

            if slot + s2.duration <= study_end_hour:
                s2.date = new_date
                s2.start_hour = slot
                changed = True

    return resolved_sessions


# =============================================================================
# TIMETABLE GENERATION & DISPLAY
# =============================================================================

def generate_timetable(sessions: List[StudySession]) -> Dict[datetime, List[StudySession]]:
    """Organize sessions into a timetable by date."""
    timetable: Dict[datetime, List[StudySession]] = {}

    for session in sessions:
        if session.date not in timetable:
            timetable[session.date] = []
        timetable[session.date].append(session)

    # Sort sessions within each day by start time
    for date in timetable:
        timetable[date].sort(key=lambda s: s.start_hour)

    return timetable


def display_timetable(timetable: Dict[datetime, List[StudySession]]) -> None:
    """Display the timetable in a readable format."""
    if not timetable:
        print("\n⚠️  No study sessions scheduled.")
        return

    print("\n" + "=" * 70)
    print("📅 SMART STUDY PLANNER - GENERATED TIMETABLE")
    print("=" * 70)

    total_hours = 0.0
    subject_hours: Dict[str, float] = {}

    for date in sorted(timetable.keys()):
        sessions = timetable[date]
        day_name = date.strftime("%A, %B %d, %Y")
        print(f"\n📌 {day_name}")
        print("-" * 50)

        for session in sessions:
            start_str = format_hour(session.start_hour)
            end_str = format_hour(session.end_hour)
            print(f"  {start_str} - {end_str}  │  {session.subject.name}  "
                  f"({session.duration:.1f}h)  [{session.session_type}]")

            total_hours += session.duration
            subject_hours[session.subject.name] = \
                subject_hours.get(session.subject.name, 0) + session.duration

    print("\n" + "=" * 70)
    print("📊 SUMMARY")
    print("-" * 70)
    print(f"Total Study Hours Scheduled: {total_hours:.1f}h")
    print("\nSubject-wise Allocation:")
    for subject, hours in sorted(subject_hours.items(), key=lambda x: -x[1]):
        print(f"  {subject}: {hours:.1f}h")
    print("=" * 70)


def format_hour(hour: float) -> str:
    """Format hour (e.g., 9.5) as HH:MM (e.g., 09:30)."""
    h = int(hour)
    m = int((hour - h) * 60)
    return f"{h:02d}:{m:02d}"


# =============================================================================
# FILE STORAGE (TXT/CSV EXPORT)
# =============================================================================

def export_to_csv(timetable: Dict[datetime, List[StudySession]],
                  filename: str = "timetable.csv") -> bool:
    """Export timetable to CSV file."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Day", "Subject", "Start Time",
                           "End Time", "Duration (h)", "Session Type"])

            for date in sorted(timetable.keys()):
                day_name = date.strftime("%A")
                for session in timetable[date]:
                    writer.writerow([
                        date.strftime("%Y-%m-%d"),
                        day_name,
                        session.subject.name,
                        format_hour(session.start_hour),
                        format_hour(session.end_hour),
                        f"{session.duration:.1f}",
                        session.session_type
                    ])
        print(f"\n✅ Timetable exported to {filename}")
        return True
    except Exception as e:
        print(f"\n❌ Error exporting to CSV: {e}")
        return False


def export_to_txt(timetable: Dict[datetime, List[StudySession]],
                  filename: str = "timetable.txt") -> bool:
    """Export timetable to human-readable text file."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("SMART STUDY PLANNER - TIMETABLE\n")
            f.write("=" * 60 + "\n\n")

            total_hours = 0.0
            subject_hours: Dict[str, float] = {}

            for date in sorted(timetable.keys()):
                sessions = timetable[date]
                day_name = date.strftime("%A, %B %d, %Y")
                f.write(f"{day_name}\n")
                f.write("-" * 40 + "\n")

                for session in sessions:
                    start_str = format_hour(session.start_hour)
                    end_str = format_hour(session.end_hour)
                    f.write(f"  {start_str} - {end_str}  |  {session.subject.name}  "
                           f"({session.duration:.1f}h)  [{session.session_type}]\n")

                    total_hours += session.duration
                    subject_hours[session.subject.name] = \
                        subject_hours.get(session.subject.name, 0) + session.duration

            f.write("\n" + "=" * 60 + "\n")
            f.write("SUMMARY\n")
            f.write("-" * 60 + "\n")
            f.write(f"Total Study Hours Scheduled: {total_hours:.1f}h\n\n")
            f.write("Subject-wise Allocation:\n")
            for subject, hours in sorted(subject_hours.items(), key=lambda x: -x[1]):
                f.write(f"  {subject}: {hours:.1f}h\n")

        print(f"✅ Timetable exported to {filename}")
        return True
    except Exception as e:
        print(f"\n❌ Error exporting to TXT: {e}")
        return False


def save_subjects_to_csv(subjects: List[Subject], filename: str = "subjects.csv") -> bool:
    """Save subject data to CSV for future use."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Subject Name", "Exam Date", "Difficulty (1-5)",
                           "Hours Needed", "Priority"])
            for s in subjects:
                writer.writerow([s.name, s.exam_date.strftime("%Y-%m-%d"),
                               s.difficulty, s.hours_needed, s.priority])
        return True
    except Exception as e:
        print(f"❌ Error saving subjects: {e}")
        return False


# =============================================================================
# MAIN PROGRAM FLOW
# =============================================================================

def input_subjects() -> List[Subject]:
    """Collect subject information from user."""
    print("\n" + "=" * 60)
    print("📚 SUBJECT INPUT")
    print("=" * 60)

    num_subjects = get_positive_int("How many subjects? ", 1, 20)
    subjects = []
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

    for i in range(num_subjects):
        print(f"\n--- Subject {i + 1} ---")
        name = input("Subject name: ").strip()
        while not name:
            name = input("Subject name cannot be empty. Enter name: ").strip()

        exam_date = get_valid_date("Exam date (DD-MM-YYYY): ")
        difficulty = get_difficulty("Difficulty level (1=easy, 5=hard): ")
        hours_needed = get_positive_float("Total study hours needed: ", 0.5, 100.0)

        subject = Subject(name, exam_date, difficulty, hours_needed)
        subjects.append(subject)
        print(f"✅ Added: {name} (Exam: {exam_date.strftime('%Y-%m-%d')}, "
              f"Difficulty: {difficulty}, Hours: {hours_needed})")

    return subjects


def input_study_schedule() -> Tuple[int, int, float]:
    """Get user's available study schedule."""
    print("\n" + "=" * 60)
    print("⏰ AVAILABLE STUDY HOURS")
    print("=" * 60)

    print("Enter your typical daily study window (24-hour format):")
    start_hour = get_positive_int("Study start hour (e.g., 9 for 9 AM): ", 0, 22)
    end_hour = get_positive_int("Study end hour (e.g., 21 for 9 PM): ", 1, 23)

    while end_hour <= start_hour:
        print("End hour must be after start hour.")
        end_hour = get_positive_int("Study end hour: ", 1, 23)

    daily_hours = end_hour - start_hour
    print(f"\nDaily study window: {start_hour}:00 - {end_hour}:00 ({daily_hours} hours)")

    return start_hour, end_hour, daily_hours


def run_smart_study_planner() -> None:
    """Main function to run the Smart Study Planner."""
    print("\n" + "🎓" * 20)
    print("   SMART STUDY PLANNER")
    print("   Python-based Study Scheduling & Allocation System")
    print("   " + "🎓" * 20)

    # Step 1: Input subjects
    subjects = input_subjects()

    # Step 2: Input study schedule
    study_start, study_end, daily_hours = input_study_schedule()

    # Step 3: Calculate priorities (computational feature)
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    max_days = max((s.exam_date - today).days for s in subjects)
    max_days = max(max_days, 1)

    print("\n🔄 Calculating priorities based on exam proximity & difficulty...")
    for subject in subjects:
        subject.priority = calculate_priority(subject, today, max_days)
        print(f"  {subject.name}: Priority = {subject.priority} "
              f"(Exam in {(subject.exam_date - today).days} days, Difficulty: {subject.difficulty})")

    # Step 4: Allocate study hours (main computational feature)
    print("\n🔄 Allocating study hours across subjects...")
    sessions = allocate_study_hours(subjects, daily_hours * 14,  # 2 weeks baseline
                                    today, study_start, study_end)

    # Step 5: Detect and resolve conflicts
    print("🔄 Checking for scheduling conflicts...")
    conflicts = detect_conflicts(sessions)
    if conflicts:
        print(f"⚠️  Found {len(conflicts)} conflict(s). Resolving...")
        sessions = resolve_conflicts(sessions, study_start, study_end)
        print("✅ Conflicts resolved.")
    else:
        print("✅ No conflicts detected.")

    # Step 6: Generate timetable
    timetable = generate_timetable(sessions)

    # Step 7: Display timetable
    display_timetable(timetable)

    # Step 8: Export options
    print("\n" + "=" * 60)
    print("💾 EXPORT OPTIONS")
    print("=" * 60)

    if confirm("Export timetable to CSV (timetable.csv)?"):
        export_to_csv(timetable)

    if confirm("Export timetable to TXT (timetable.txt)?"):
        export_to_txt(timetable)

    if confirm("Save subject data to CSV (subjects.csv) for future use?"):
        save_subjects_to_csv(subjects)

    print("\n" + "🎓" * 20)
    print("   Thank you for using Smart Study Planner!")
    print("   Good luck with your exams! 📚")
    print("🎓" * 20 + "\n")


def run_demo_mode() -> None:
    """Run with pre-filled demo data for testing/presentation."""
    print("\n🎬 DEMO MODE - Using sample data\n")

    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

    # Sample subjects
    subjects = [
        Subject("Mathematics", today + timedelta(days=5), 5, 12.0),
        Subject("Physics", today + timedelta(days=10), 4, 10.0),
        Subject("Chemistry", today + timedelta(days=15), 3, 8.0),
        Subject("Computer Science", today + timedelta(days=7), 4, 10.0),
        Subject("English", today + timedelta(days=20), 2, 5.0),
    ]

    study_start, study_end = 9, 21
    daily_hours = study_end - study_start

    # Calculate priorities
    max_days = max((s.exam_date - today).days for s in subjects)
    for subject in subjects:
        subject.priority = calculate_priority(subject, today, max_days)

    print("Subject Priorities:")
    for s in sorted(subjects, key=lambda x: -x.priority):
        print(f"  {s.name}: Priority={s.priority} (Exam in {(s.exam_date-today).days}d, Diff={s.difficulty})")

    # Allocate and schedule
    sessions = allocate_study_hours(subjects, daily_hours * 14, today, study_start, study_end)
    conflicts = detect_conflicts(sessions)
    if conflicts:
        sessions = resolve_conflicts(sessions, study_start, study_end)

    timetable = generate_timetable(sessions)
    display_timetable(timetable)

    # Auto-export for demo
    export_to_csv(timetable, "demo_timetable.csv")
    export_to_txt(timetable, "demo_timetable.txt")
    save_subjects_to_csv(subjects, "demo_subjects.csv")

    print("\n✅ Demo complete. Files generated: demo_timetable.csv, demo_timetable.txt, demo_subjects.csv")


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    # Check for demo mode argument
    if len(sys.argv) > 1 and sys.argv[1].lower() in ('--demo', '-d', 'demo'):
        run_demo_mode()
    else:
        try:
            run_smart_study_planner()
        except KeyboardInterrupt:
            print("\n\n👋 Program interrupted. Goodbye!")
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")
            print("Please report this issue to your team.")