\# Route Finder Integration Guide



\## 1. Module Description



The `route\_finder.py` module handles the Find a Route feature of PySakay. It allows users to enter their origin and destination, view available routes, select a route, and see the estimated fare and trip details.



\## 2. Required Files



The route finder uses the following modules:



\- `route\_finder.py` – Handles the route-searching process.

\- `path\_finder.py` – Finds possible paths between stops.

\- `rides.py` – Groups route segments into rides and counts transfers.

\- `fare.py` – Computes the estimated fare.

\- `settings.py` – Contains the fare settings.

\- `trip\_history.py` – Saves the trip records.

\- `network.py` – Provides the available stops and route connections.



Make sure these files are in the project folder.



\## 3. Importing the Module



Add this import statement to `main.py`:



```python

from route\_finder import run\_route\_finder

```



\## 4. Calling the Function



Under the Find a Route option in the main menu, call the function:



```python

if choice == "1":

&#x20;   run\_route\_finder(network)

```



Pass the `network` dictionary loaded by the main application. This allows the route finder to use the available stops and route connections.



There is no need to load the network again inside `route\_finder.py`.



\## 5. Function Information



\*\*Function:\*\* `run\_route\_finder(network)`



\*\*Parameter:\*\*

\- `network` – Contains the available stops and route connections.



\*\*Return value:\*\*



\- Returns `None` if no route is available or no route is selected.

\- Returns the selected trip details if a route is selected. These include the origin, destination, passenger type, selected path, rides, transfers, total distance, fare breakdown, total fare, and trip history status.



\## 6. Route Finder Process



1\. The user selects Find a Route from the main menu.

2\. The user enters an origin and destination.

3\. The system checks the inputs and searches for available routes.

4\. The available routes are displayed.

5\. The user selects a route.

6\. The system computes the rides, transfers, distance, and fare.

7\. The selected trip details are displayed.

8\. The trip record is saved to the trip history.



\## 7. Testing



After integrating the module with `main.py`, check the following:



\- Find a Route opens correctly.

\- The system handles invalid or empty inputs.

\- Available routes are displayed.

\- The selected route shows the correct trip details.

\- The fare is computed correctly.

\- The trip record is saved.

\- The user can return to the main menu.



\## 8. Additional Notes



The route finder uses the existing modules of PySakay. Make sure the required files are available in the project folder when running the application.



\*\*Prepared by:\*\* Lea Valdez  

\*\*Module:\*\* `route\_finder.py`  

\*\*Project:\*\* CMSC 202 – Group 12, PySakay

