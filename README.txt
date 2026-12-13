PySakay – Para Po! Jeepney Route Finder

CMSC 202 Final Project · Group 12 – PySakay · Option A · Group Seed 7614

---

1. Project Description

PySakay is a Python-based, text-driven Jeepney Route Finder developed for CMSC 202. 
It helps commuters identify possible jeepney routes between their chosen origin and destination. 
The system finds possible paths, considers route connections and transfers, and calculates estimated 
fares based on the group's computed fare settings. It also includes an administrative mode for managing 
stops and route connections.

---

2. Project Information

Item  |  Details
Course  |  CMSC 202
Project Option  |  Option A – Para Po! Jeepney Route Finder
Group  |  Group 12 – PySakay
Group Seed  |  7614

---

3. Group Members and Responsibilities

Member  |  Role  |  Assigned Module / Responsibility
Jess David Doria  |  Team Lead  |  Trip History (trip_history.py)
Marizen Simon  |  Integration Lead  |  Main Program and Settings (main.py, settings.py)
Blessed Valencia  |  Data and Files Lead  |  Network Management (network.py)
Lea Valdez  |  Quality and Testing Lead  |  Route Finder (route_finder.py)
Kristel Hernandez  |  Documentation Lead  |  Administrative Functions (admin.py)
Jethneil Joem Calayan  |  Feature Programmer 1  |  Path Finder (path_finder.py)
Romilton Sumawang  |  Feature Programmer 2  |  Fare Calculation (fare.py)
Jessamaine Tangoan  |  Feature Programmer 3  |  Ride Grouping and Transfers (rides.py)

---

4. Computed Fare Settings

Setting  |  Value
Base Fare  |  PHP 15.00
Base Distance  |  3 km
Additional Fare  |  PHP 2.00 per extra km
Passenger Discount  |  15%

---

5. Main Features

#  |  Feature  |  Description
1  |  Find a Route  |  Allows users to enter their origin and destination and view possible paths.
2  |  View All Stops  |  Displays the available stops in the system.
3  |  Admin Mode  |  Allows administrators to add and remove stops and route segments.
4  |  Most Searched Destinations  |  Displays the five most frequently searched destinations.
5  |  Exit  |  Closes the application.

---

6. Administrative Functions

The Admin Mode includes the following operations:

Operation  |  Description
Add Stop  |  Add new stops while checking for duplicate entries.
Remove Stop  |  Remove existing stops and automatically remove connected route segments.
Add Route Segment  |  Add one-way or two-way route segments.
Distance Validation  |  Validate route distances greater than 0 km with one decimal place.
Remove Route Segment  |  Remove existing route segments.
Save Changes  |  Save updated stop and route records to the corresponding CSV files.

---

7. Section 6 Programming Topics Checklist

[x] indicates that the requirement is met.

[x] 1. Sequential statements
    settings.py - display_start_screen(): displays the program title, group
    name, members, Group Seed and computed fare settings.
    main.py - main(): loads settings and data before opening the menu.
    route_finder.py - run_route_finder(): collects input, processes routes,
    displays results and saves the selected trip.

[x] 2. Conditionals
    route_finder.py - get_passenger_type(): uses an if/elif/else chain with
    five branches to determine passenger type and discount eligibility.
    route_finder.py - rank_routes(): selects the route ranking criteria.

[x] 3. Loops
    main.py - main_menu(): while loop repeats until Exit is selected.
    route_finder.py - get_total_distance(): for loop sums segment distances.
    rides.py - split_path_into_rides(): for loop groups route segments.
    admin.py - get_valid_distance(): while loop repeats distance validation.

[x] 4. Functions
    The program has 42 functions across nine Python files,
    with at least one significant function assigned to each member.
    Examples of member contributions:
    trip_history.py - save_trip_search() (Jess David Doria)
    settings.py - get_group_settings() (Marizen Simon)
    network.py - load_network() (Blessed Valencia)
    route_finder.py - run_route_finder() (Lea Valdez)
    admin.py - add_segment() (Kristel Hernandez)
    path_finder.py - find_paths() (Jethneil Joem Calayan)
    fare.py - calculate_path_fare_and_breakdown() (Romilton Sumawang)
    rides.py - split_path_into_rides() (Jessamaine Tangoan)
    Additional functions with parameters and return values include
    network.py - load_stops(), create_default_stops(), create_default_routes();
    route_finder.py - get_total_distance(), rank_routes(), process_routes(),
    and select_route(). Reusable functions separate the program's tasks.

[x] 5. Recursion
    path_finder.py - find_paths(): recursively explores unvisited neighboring
    stops. The BASE CASE and RECURSIVE CASE are marked in comments.

[x] 6. Lists and strings
    rides.py - split_path_into_rides(): groups segments into a list of rides.
    admin.py - add_stop(): uses strip() and lower() to process stop names.
    trip_history.py - save_trip_search(): uses join() to build route text.

[x] 7. Dictionaries
    network.py - load_network(): maps stops to their route connections.
    trip_history.py - show_top_destinations(): counts destination searches.
    settings.py - get_group_settings(): computes and returns fare settings
    from the Group Seed.
    fare.py - calculate_path_fare_and_breakdown(): returns a dictionary
    containing the total fare and fare breakdown.

[x] 8. File manipulation
    network.py - load_stops(), load_network(): read CSV data at startup.
    admin.py - save_stops(), save_routes(): save updated CSV records.
    trip_history.py - save_trip_search(): writes the trip search log.
    Data files: data/stops.csv, data/routes.csv, data/trip_history.csv.

[x] 9. Input validation
    settings.py - get_valid_menu_choice(): rejects invalid menu choices.
    route_finder.py - get_trip_details(): validates origin and destination.
    admin.py - get_valid_distance(): rejects invalid distances and asks again.
    Testing covered invalid inputs at every menu and in Admin Mode,
    including empty and duplicate stop names, unknown stops, abc, -1, 0,
    1.25 and an invalid connection type. Each invalid entry produced a
    clear message without crashing. Invalid administrative entries return
    to the Admin menu, which prompts the user again.

[x] 10. Missing or broken files
    network.py - load_stops(), load_network(): check for missing files and
    handle file-opening errors.
    network.py - create_default_stops(), create_default_routes(): recreate
    missing CSV files with default records.
    trip_history.py - show_top_destinations(): reports when no trips exist.
    Testing confirmed that a deleted routes.csv is rebuilt, a missing
    trip_history.csv displays "No trips yet.", and a stops.csv with a
    missing required column displays a clear error and stops without
    a traceback.

[x] 11. Standard library only
    Only csv, os, math, datetime and decimal are imported, besides local
    project modules. No pip packages are required.

[x] 12. Comments and naming
    All 42 functions have author tags and docstrings, with descriptive
    variable and function names.
    Examples: path_finder.py - find_paths(); network.py - load_network();
    admin.py - add_segment(); route_finder.py - run_route_finder().

---

8. Technologies Used

Technology
Python 3
CSV file handling
Python Standard Library
GitHub

---

9. How to Run

a. Extract the contents of the submitted ZIP file.
b. Open the extracted CMSC202_PySakay_OptionA folder.
c. Ensure that Python 3 is installed on your computer.
d. Make sure the data/ folder contains the required CSV files.
e. Open the terminal inside the project folder (the folder containing main.py).
f. Run the application using the appropriate command:
        Windows: python main.py
        macOS / Linux: python3 main.py
g. Follow the instructions displayed on the Main Menu.

Note: The program uses only the Python Standard Library. No additional packages or dependencies need to be installed.

---

10. Project Structure

CMSC202_PySakay_OptionA/
│
├── README.txt
├── design_document.pdf
├── main.py
├── admin.py
├── network.py
├── settings.py
├── trip_history.py
├── route_finder.py
├── path_finder.py
├── fare.py
├── rides.py
│
├── data/
│   ├── stops.csv
│   ├── routes.csv
│   └── trip_history.csv
│
├── sample_outputs/
├── versions/
├── contribution_log.csv
└── version_log.txt

---

11. AI Use Disclosure

1. Jess David Doria
   Tools: ChatGPT (OpenAI) and Claude (Anthropic)
   What was asked: Asked AI to explain each section of the design guide
   in detail, such as expectations and how the group should approach the
   completion of the project, helped check the code I initially developed,
   and validated if the working files are within the requirements.
   How it helped: Generated a team plan that we used as our guide in what
   should be prepared and submitted per week, explained code behavior and errors, 
   and identified items in the working files requiring revision.

2. Marizen Simon
   Tools Used: Microsoft Copilot
   What Was Asked: Asked for guidance on Python syntax and Git commands.
   How It Helped: Provided explanations and troubleshooting suggestions to
   help understand errors and resolve issues.

3. Blessed Valencia
   Tools: ChatGPT (OpenAI) and Microsoft Copilot
   What was asked:  Asked AI to clarify project requirements,
   review my initial network.py code, and suggest improvements
   to data validation and error handling.
   How it helped:  Clarified the requirements, helped identify
   potential coding issues, and guided improvements to CSV
   loading and missing-file handling.

4. Lea Valdez
   Tools: ChatGPT (OpenAI)
   What was asked:  Help with understanding and checking my code, 
   fixing errors, improving route sorting and input validation,
   and testing the program.
   How it helped:  It gave me suggestions and explanations that
   helped me understand the code and fix some issues. I also used
   it as a guide when testing the program.

5. Kristel Hernandez
   Tools Used: ChatGPT (OpenAI) and Claude (Anthropic)
   What was asked: We asked for checking our code, fixing possible
   errors, and organizing our project documentation, including the 
   design document and README.
   How it helped: These tools helped us understand some parts of the
   project better, gave us suggestions on how to improve our code and
   documentation, and helped us identify possible errors. We used their
   responses as a guide and reviewed the suggestions.

6. Jethneil Joem Calayan
   Tools Used: ChatGPT
   What Was Asked: Asked whether a built-in function exists for a
   specific task (e.g., copying a value and assigning it to a new variable).
   How It Helped: Recommended appropriate and allowed built-in functions and
   explained their syntax and usage, helping with code debugging and identifying 
   suitable functions for specific programming tasks.

7. Romilton Sumawang
   Tools: Claude (Anthropic)
   What was asked for: A team-only study and QA portal for PySakay 
   that explains the code, copies its logic into a browser simulator, 
   runs TC-01 to TC-15, and tracks the rubric and Live Q&A prep.
   How it helped: Every member learned the full codebase, outputs were 
   quicker to check, and we found spec gaps before submitting. The portal
   is not part of the submission. The PySakay code is our own work.

8. Jessamaine Tangoan
   Tools: Claude (Anthropic)
   What was asked:  Assistance with debugging my code and reviewing
   my pseudocode based on my planned program flow.
   How it helped:  Helped identify errors and improve clarity while
   following the logic and approach I developed.

All group members are responsible for understanding, reviewing, testing, 
and verifying their respective contributions and the final program.

---

12. Demonstration Video

YouTube Link: https://youtu.be/5zbJyT9nfA0?si=T1WWNNRXx7Xj7VBv
The demonstration video presents the PySakay system, its main features, 
and the contributions of the group members.
