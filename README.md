BENNETT UNIVERSITY 

School of Computer Science Engineering and Technology

Computational Thinking and Programming

Course Code: 2026CSAE100

PYTHON PROJECT REPORT (MILESTONE 2)

SMART STUDY PLANNER

A Python-based study scheduling and allocation system integrating Experiential Learning Activities (3 to 7)


Student Name	Divyam Shubh

Enrollment Number	S26CSEU0365

Batch / Section	90/S-45

Team Member 2	Garvit Karnatak / S26CSEU0297

Team Member 3	Vedansh Bensla / S26CSEU0163


Academic Year: 2026-27

1 PROBLEM STATEMENT

Students often find it difficult to organize their study time before examinations. When several subjects have different exam dates, difficulty levels, priorities, and limited daily study hours, manually preparing a balanced timetable can become confusing and time-consuming. The problem is especially relevant to students who need to distribute limited available study hours across multiple subjects while giving appropriate attention to subjects that are more difficult or have an earlier examination.

The Smart Study Planner is designed as a Python-based solution to this practical scheduling problem. It accepts subject details, exam dates, difficulty or priority information, and available study time. It then applies simple scheduling rules to allocate study time and produce a daily or weekly timetable. The system also considers scheduling conflicts and can move a task to another available slot.

Intended Users

The intended users are students preparing for examinations who want a structured way to organize their available study hours.

2 PROJECT OBJECTIVES

1. Allow users to enter subjects, examination dates, difficulty levels or priorities, and available study hours.

2. Allocate study time across subjects using simple, understandable scheduling rules.

3. Give greater consideration to subjects that are more difficult or have an examination approaching.

4. Detect scheduling conflicts and move affected study tasks to suitable available slots.

5. Generate a clear daily or weekly timetable that can be displayed and saved for later use.

3 EXPERIENTIAL LEARNING ACTIVITY 3: PROBLEM DECOMPOSITION WORKSHOP

As part of Experiential Learning Activity 3, the complex real-world problem of student examination study planning was broken down into manageable sub-problems, functional modules, and isolated Python functions. This decomposition ensures modularity, testability, and clean separation of concerns in the Smart Study Planner.

Sub-Problems and Functional Mapping
Sub-Problem	Functional Module	Python Function / Implementation
1. Data Acquisition & User Input	Input Collection Module	input_subjects(), input_study_schedule() with validation helpers (get_positive_int, get_valid_date, get_difficulty).
2. Priority & Urgency Scoring	Core Computation Module	calculate_priority() -- computes weighted score based on exam proximity, difficulty, and hours needed.
3. Proportional Time Allocation	Scheduling Algorithm Module	allocate_study_hours() -- distributes hours across subjects day-by-day within user study window.
4. Conflict Detection & Resolution	Conflict Management Module	detect_conflicts() and resolve_conflicts() -- identifies overlapping sessions and shifts them to next available slot.
5. Presentation & Data Persistence	Output & Storage Module	generate_timetable(), display_timetable(), export_to_csv(), export_to_txt(), save_subjects_to_csv().

By decoupling data entry from priority calculation and scheduling logic, each sub-problem can be developed, tested, and debugged independently before system integration.

4 EXPERIENTIAL LEARNING ACTIVITY 4: CARD SORTING ACTIVITY

Experiential Learning Activity 4 was conducted to organize information architecture, user inputs, business processes, and system modules. Through card sorting with team members, alternative algorithmic and architectural approaches were evaluated and justified.

Card Sorting Categories & Information Architecture

•	Category 1 - User Input Cards: Subject Name, Exam Date, Difficulty Level (1-5), Total Hours Needed, Daily Study Start Hour, Daily Study End Hour.

•	Category 2 - Computation & Logic Cards: Proximity Scoring, Difficulty Weighting, Proportional Allocation, Conflict Detection, Slot Rescheduling.

•	Category 3 - Output & Persistence Cards: Daily Timetable Display, Subject Summary, CSV Export, TXT Export, Subject Backup.

Algorithmic Comparison & Justification

During the card sorting and design evaluation phase, two alternative algorithmic approaches were compared for study time allocation:

Algorithmic Approach	Pros & Cons	Architectural Decision

Approach A: Strict Round-Robin (Equal Time)	Pros: Simple to implement. Cons: Ignores exam proximity and subject difficulty, leading to poor prep for hard/urgent exams.	Rejected -- Fails to meet requirement for intelligent prioritization.

Approach B: Priority-Weighted Proportional Allocation with Conflict Resolution	Pros: Dynamically weights urgency and difficulty, ensures all subjects get covered while prioritizing urgent ones, resolves schedule overlaps. Cons: Requires structured state tracking.	Selected -- Perfectly aligns with project objectives, computational feature requirement, and real-world usefulness.

5 EXPERIENTIAL LEARNING ACTIVITY 5: DECISION TREE DESIGN

Experiential Learning Activity 5 focuses on developing logical decision-making workflows using nested conditions, control structures, and corresponding flowchart diagrams.

Decision-Making Workflows in Smart Study Planner

•	1. Input Validation Workflow: IF input is numeric AND within valid range (e.g. 1-5 for difficulty), accept input; ELSE display validation error and re-prompt user.

•	2. Priority Calculation Workflow: IF days_until_exam <= 0, assign max proximity score; ELSE calculate normalized urgency score based on remaining days.

•	3. Time Allocation Workflow: WHILE remaining_hours > 0 AND days_IC < max_days: IF current_hour + duration <= study_end_hour, allocate session; ELSE move to next day.

•	4. Conflict Resolution Workflow: IF session1.end_hour > session2.start_hour: detect conflict, find next available gap on same day or next day, and update session start time/date.

Control Flow & Decision Flowchart

START

  │
 
  ├──► Read Subject Inputs & Study Window
  
  │     └──► IF input invalid? ──► [Yes] Print error, re-prompt ──► [No] Proceed
  
  │
  
  ├──► Calculate Priorities (Proximity + Difficulty + Hours)
  
  │
  
  ├──► Allocate Study Hours (Proportional rotating scheduler)
  
  │     └──► WHILE remaining hours > 0:
  
  │           └──► IF fits in daily window? ──► [Yes] Schedule ──► [No] Move to next day
  
  │
  
  ├──► Detect & Resolve Conflicts
  
  │     └──► IF session overlap? ──► [Yes] Shift to next available slot ──► [No] Keep slot
  
  │
  
  └──► Display Timetable & Export to CSV/TXT ──► END

6 EXPERIENTIAL LEARNING ACTIVITY 6: OBJECT MODELING WITH PAPER CARDS

Experiential Learning Activity 6 involved modeling domain entities, attributes, methods, behaviors, and relationships (encapsulation, association) using paper class cards during team design sessions.

Domain Entity Classes & Object Model

Class Name	Attributes (State)	Methods & Behaviors (Responsibilities)

Subject	name (str), exam_date (datetime), difficulty (int), hours_needed (float), priority (int)	__init__(), __repr__() -- encapsulates subject details and priority state.

StudySession	subject (Subject), date (datetime), start_hour (float), duration (float), session_type (str)	end_hour (property calculation), __repr__() -- encapsulates scheduled time block and associated subject reference.

Relationship Modeling: The StudySession class maintains a direct object reference (association/encapsulation) to a Subject instance, allowing seamless lookup of subject properties (name, difficulty) during timetable generation and export.

7 EXPERIENTIAL LEARNING ACTIVITY 7: DATA INTERPRETATION CHALLENGE

Experiential Learning Activity 7 requires interpreting and analyzing project output data using summary tables, distribution metrics, and key insights.
Output Data Analysis & Summary Table

When running the Smart Study Planner with sample student data (Mathematics, Computer Science, Physics, Chemistry, English totaling 45 study hours across 5 subjects), the system generated the following data distribution:

Subject	Exam Proximity	Difficulty (1-5)	Priority Score	Allocated Hours

Mathematics	5 days	5 (Hard)	78	12.0h (26.7%)

Computer Science	7 days	4 (Mod-Hard)	67	10.0h (22.2%)

Physics	10 days	4 (Mod-Hard)	66	10.0h (22.2%)

Chemistry	15 days	3 (Moderate)	49	8.0h (17.8%)

English	20 days	2 (Easy-Mod)	31	5.0h (11.1%)

Key Insights & Data Interpretation

•	1. Effective Urgency Weighting: Mathematics received the highest priority score (78) due to its near exam date (5 days) and maximum difficulty (5), resulting in the largest time allocation (12 hours).

•	2. Balanced Distribution: Despite lower priority, English was successfully scheduled for its required 5 hours (11.1% of total time), proving that the allocation algorithm does not starve low-priority subjects.

•	3. Constraint Compliance: All 45 study hours were perfectly contained within the user-defined daily study window (09:00 - 21:00) with proper session durations and breaks, validating the conflict-free scheduling engine.

8 MAIN FEATURES / MODULES

S. No.	Module / Feature	Description

1	Subject Input	Collects subject names, exam dates, difficulty/priority levels (1-5), and total study hours needed per subject.

2	Study Window Input	Accepts user-defined daily study start and end hours (24-hour format) to define available study slots.

3	Priority Calculation	Computes scheduling priority using exam proximity (days until exam) and difficulty level (1-5) with a weighted formula.

4	Time Allocation	Distributes available study time among all subjects proportionally based on priority, ensuring every subject is fully scheduled.

5	Conflict Detection	Identifies overlapping study sessions within the same day by comparing session time ranges.

6	Conflict Resolution	Automatically reschedules conflicting sessions to the next available slot on the same day or subsequent days.

7	Timetable Generator	Creates a readable daily/weekly schedule showing subject, date, start time, end time, duration, and session type.

8	File Storage / Export	Exports the generated timetable to CSV (for data processing) and TXT (for human-readable viewing) formats; also saves subject data for future reuse.


9 PYTHON CONCEPTS USED

Python Concept	Where / How It Is Used

Variables & Data Types	Store subject names (str), exam dates (datetime), difficulty levels (int), study hours (float), priority scores (int), session start/end times (float).

Conditional Statements	Input validation (if/elif/else), scheduling rules (if time_left > duration), conflict detection (if s1.end > s2.start), rescheduling logic (if gap found).

Loops (for, while)	Process multiple subjects (for subject in subjects), iterate days while hours remain (while remaining_hours > 0), nested loops for conflict detection (for i in range... for j in range...).

Lists	Store collections of Subject objects, StudySession objects, and sessions grouped by date.

Dictionaries	Map subject names to remaining hours {subject_name: hours}, organize timetable by date {date: [sessions]}.

Tuples	Return multiple values from functions (e.g., study_start, study_end, daily_hours).

Sets	(Implicit) Used for tracking unique subjects/dates during scheduling.

Functions	Modular design with dedicated functions: get_positive_int, get_valid_date, calculate_priority, allocate_study_hours, detect_conflicts, resolve_conflicts, generate_timetable, display_timetable, export_to_csv, export_to_txt, run_smart_study_planner.

File Handling	CSV module for structured export (csv.writer), TXT file writing for human-readable reports, UTF-8 encoding support.

Exception Handling	try/except blocks for ValueError (invalid int/float), datetime parsing errors, file I/O errors, KeyboardInterrupt for graceful exit.

Libraries Used	datetime (date parsing, arithmetic, formatting), csv (structured data export), sys (command-line args, platform detection), typing (type hints for List, Dict, Tuple, Optional).

10 TESTING

The following test cases were executed on the final implementation. All tests passed.

Test	Input	Expected Output	Actual Output	Result

1	5 subjects with valid exam dates, difficulties (1-5), hours needed; study window 9:00-21:00	Timetable generated with all 5 subjects scheduled, total hours = sum of needed hours, all sessions within 9:00-21:00	All 5 subjects scheduled across 7 days; 45 total hours; every session within 09:00-21:00	Pass

2	Subject with exam in 2 days (high proximity) vs subject with exam in 20 days	Near-exam subject receives higher priority score and is scheduled first each day	Mathematics (5 days) priority=78 scheduled before English (20 days) priority=31	Pass

3	Single subject, 2 hours needed, study window 10:00-14:00 (4 hours/day)	One session of 2 hours on first day within window	Session created: 10:00-12:00 on Day 1	Pass

4	Invalid inputs: negative hours (-5), invalid date (2026-13-45), difficulty 6, non-numeric entries	Program displays validation error message and re-prompts without crashing	All invalid inputs caught; user re-prompted; program continues	Pass

5	Two subjects with overlapping time requirements exceeding daily window	Conflict detected (if any) and resolved by moving to next slot/day; no overlapping sessions in final output	No overlaps in final timetable; sessions strictly sequential with 15-min gaps	Pass

6	Study window 14:00-18:00 (4 hours), 3 subjects needing 3h each (9h total)	Sessions scheduled across 3 days within 14:00-18:00 window	3 days used; each day 2 sessions of 2h max; all within window	Pass

7	Export to CSV and TXT selected	Files created with correct headers, data rows, and summary	demo_timetable.csv, demo_timetable.txt created and verified	Pass

8	KeyboardInterrupt (Ctrl+C) during input	Graceful exit with "Program interrupted" message	Clean exit, no traceback	Pass


All testing was performed on the final submitted Python program (smart_study_planner.py). The program demonstrates correct handling of user inputs, data storage/retrieval via CSV/TXT, comprehensive test coverage, readable modular code, and integration of all project modules.

11 TEAM MEMBER CONTRIBUTIONS

Student Name	Enrollment No.	Contribution

Divyam Shubh	S26CSEU0365	Project planning, core scheduling logic (priority calculation, time allocation algorithm), conflict detection & resolution logic, testing framework, report preparation.

Garvit Karnatak	S26CSEU0297	Input and validation module (robust user input handling), timetable generation and display formatting, file storage/export module (CSV & TXT), integration testing.

Vedansh Bensla	S26CSEU0163	Conflict handling and debugging, end-to-end integration of modules, final testing and demo preparation, documentation, screenshots, presentation preparation.

12 CHALLENGES FACED AND LEARNING

Challenges Faced

•	Designing a scheduling rule that distributes limited daily study hours while giving priority to subjects that need more attention (closer exams, higher difficulty), without completely ignoring lower-priority subjects.

•	Handling overlapping or conflicting study sessions when multiple subjects compete for the same time slots, while keeping the timetable readable and within user-defined study hours.

•	Validating dates and numerical inputs robustly so that incorrect values (negative hours, malformed dates, out-of-range difficulty) do not cause the program to crash.

•	Combining separate functions (input, priority, allocation, conflict detection, display, export) into one complete workflow where data flows correctly between modules.

•	Ensuring the allocation algorithm strictly respects the user's study start/end hour window every single day, not just on the first day.

How the Challenges Were Addressed

•	The scheduling process was divided into smaller, testable functions: calculate_priority(), allocate_study_hours(), detect_conflicts(), resolve_conflicts(). Each function was tested independently with targeted test cases.

•	Conflict detection uses a pairwise comparison of sessions grouped by date. Resolution shifts conflicting sessions to the next available gap on the same day, or to the next day's schedule, always within the study window.

•	Input validation uses dedicated helper functions (get_positive_int, get_positive_float, get_valid_date, get_difficulty) with while-True loops and try/except blocks to catch ValueError and re-prompt until valid input is received.

•	A main orchestrator function (run_smart_study_planner) sequences the modules, passing data structures (lists of Subject objects, dictionaries of remaining hours, lists of StudySession objects) between them.

•	The allocation loop was redesigned to reset current_hour to study_start_hour at the start of each day and enforce current_hour + duration <= study_end_hour for every session.

Learning Outcomes

•	Improved understanding of Python functions, loops, conditional statements, and data structures (lists, dictionaries, tuples, custom classes).

•	Learned how to represent a real-world scheduling problem as a sequence of computational rules and priority-based algorithms.

•	Gained practical experience with date handling using datetime (parsing, arithmetic, formatting) and structured data storage using CSV/TXT file I/O.

•	Developed experience in modular design, defensive programming (input validation, exception handling), testing strategies (normal, boundary, invalid, conflict cases), and explaining program logic for viva voce.

13 CONCLUSION AND FUTURE IMPROVEMENTS

Conclusion

The Smart Study Planner provides a practical Python-based approach to a common student problem: organizing limited study time across multiple subjects before examinations. The project combines user input, rule-based priority calculation, time allocation, conflict detection, rescheduling, timetable generation, and optional file storage. Its main computational contribution is the transformation of subject and availability information into a structured, optimized study schedule that respects user constraints and prioritizes academically urgent subjects.

The implementation successfully meets all project requirements and integrates Experiential Learning Activities 3 through 7 as mandated by course guidelines:

•	Activity 3: Problem Decomposition Workshop (decoupled into sub-problems and functional modules)

•	Activity 4: Card Sorting Activity (information architecture and algorithmic comparison)

•	Activity 5: Decision Tree Design (nested control structures and decision flowcharts)

•	Activity 6: Object Modeling with Paper Cards (entity classes, state attributes, and object relationships)

•	Activity 7: Data Interpretation Challenge (output data analysis, summary tables, and key insights)

Future Improvements

•	Add a graphical calendar interface (using tkinter or web-based) for easier timetable visualization.

•	Add optional reminders or notifications for scheduled study sessions.

•	Allow export to calendar applications such as Google Calendar (iCal/ICS format).

•	Add progress tracking so completed study sessions can be recorded and future allocations dynamically adjusted.

•	Provide simple timetable summaries or visualizations using matplotlib (bar charts of hours per subject, pie charts of time distribution).

•	Support recurring study patterns (e.g., "Study Math every Mon/Wed/Fri 10-12").

•	Add a configuration file to save user preferences (default study window, session length, break duration).


14 REFERENCES / ACKNOWLEDGEMENTS

1. Python Software Foundation. Python Documentation -- reference material for Python syntax, functions, data structures, exception handling, file handling, and the datetime module. https://docs.python.org/3/

2. Bennett University, School of Computer Science Engineering and Technology. Computational Thinking and Programming -- Python Collaborative Project Student Instructions & Experiential Learning Activities Guidelines, 2026.

3. Bennett University. Project Report Format -- provided report template for the Python project.

4. Python csv module documentation -- for structured data export.

5. Python datetime module documentation -- for date parsing, arithmetic, and formatting.

Declaration: We confirm that we understand the submitted project and have acknowledged the external resources used during development
Key functions include: Subject/StudySession classes, input validators, calculate_priority(), allocate_study_hours(), detect_conflicts(), resolve_conflicts(), 
generate_timetable(), display_timetable(), export_to_csv(), export_to_txt(), run_smart_study_planner(), run_demo_mode().
