# Year in Music – Setup and Usage Guide

## 1.Requirements to run the tasks:
* **Python 3** installed on the computer.
* **Flask** library installed. If not open a terminal and run:
  `py -m pip install flask`

## 2. Download the Repository
Clone the GitHub repository (or download it as a ZIP file and extract it), then open a terminal inside the project folder:
`git clone <YOUR_GITHUB_REPO_URL>`
`cd MIT_GTL_CY_27`

Ensure the files are arranged as follows:
`MIT_GTL_CY_27/
├── README.md              # General overview
├── task1/
│   ├── task1.py
│   ├── plays.txt          # Sample input file for Task 1
│   └── README.md          # Instructions on how to run Task 1
├── task2/
│   ├── task2.py
│   ├── plays.txt          # Sample input file for Task 2
│   └── README.md          # Instructions on how to run Task 2
├── task3/
│   ├── task3.py
│   ├── history.json       # Sample input file for Task 3
│   └── README.md          # Instructions on how to run Task 3
└── task4/
    ├── task4.py
    ├── history.json       # Sample input file for Task 4
    ├── templates/
    │   └── task4.html     # HTML template for the web view
    └── README.md          # Instructions on how to run Task 4`
*Note: you can add more .json files to try the program with different data
*Note: The `uploads/` folder is created automatically when `task4.py` starts

## 3. Running Tasks 1–3 (Command Line)
Tasks 1 to 3 can be executed directly in the terminal.
To run Task 1:
`python task1.py history.json`
To run Task 2:
`python task2.py history.json --year 2026`
To run Task 3:
`python task3.py history.json --year 2026 --top 5`

*Note:Use `py` instead of `python` on Windows if needed.

## 4. Running Task 4 (Web Service)

Step A: Start the Server
In the terminal inside the project folder, start the Flask web server:
`python task4.py`
The service will start locally at `http://127.0.0.1:5000`. Leave this terminal window open while using the service.

Step B: Upload a Listening History (`POST /histories`)
Open a second terminal in the project folder and send a JSON listening history file to the server:
*On Windows (PowerShell):
  ` curl.exe -X POST [http://127.0.0.1:5000/histories](http://127.0.0.1:5000/histories) -H "Content-Type: application/json" --data-binary "@history.json" `
*`.exe` can be removed if you are not using windows

The server will save the file to disk (`uploads/1.json`) and respond with an ID:
`{"id": "1"}`

Step C: View the Results (`GET`)
Open any web browser and visit:
*Shareable HTML Web Page:
  `http://127.0.0.1:5000/histories/1/wrapped?year=2026&top=3`
Replace `1` with the returned ID,`2026` with the year you want and `3` with how many top (artists/tracks) you want in your wrapped
For summary: replace `wrapped` with `summary`

Step D: Error Handling & Persistence
* Stored: Uploaded histories remain stored in the `uploads/` folder even if the server is stopped (`Ctrl + C`) and restarted.
* Error Responses: Invalid JSON bodies, missing/invalid `year` or `top` parameters, or non-existent history IDs return error messages