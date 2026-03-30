# REET

> A client-server network communication and file transfer framework with middlebox interception, traffic analysis, and data visualization.

---

## 📁 Project Structure

```
REET/
├── client/           # Client-side logic for initiating connections and file transfers
├── server/           # Server-side logic for handling incoming requests and data
├── middlebox/        # Network middlebox for intercepting and inspecting traffic
├── analyzer/         # Traffic/data analysis modules
├── visualization/    # Visual output and reporting of analyzed data
├── utils/            # Shared utility functions and helpers
├── templates/        # HTML templates for the web interface
├── logs/             # Log files generated during runtime
├── bigfile.txt       # Sample large file for transfer testing
├── testfile.txt      # Sample test file
└── received_file.txt # Output from file transfer tests
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- A modern web browser (for the HTML-based visualization interface)

### Installation

```bash
# Clone the repository
git clone https://github.com/rprabhat03/REET.git
cd REET
```

Install any required Python dependencies:

```bash
pip install -r requirements.txt
```

> If no `requirements.txt` exists, check individual module files for imports and install as needed.

---

## ⚙️ Usage

### 1. Start the Server

```bash
cd server
python server.py
```

### 2. Start the Middlebox (optional, for traffic interception)

```bash
cd middlebox
python middlebox.py
```

### 3. Run the Client

```bash
cd client
python client.py
```

### 4. Analyze Traffic

```bash
cd analyzer
python analyzer.py
```

### 5. View Visualizations

Open the HTML templates in your browser or run the visualization module:

```bash
cd visualization
python visualize.py
```

---

## 🔍 Features

- **Client-Server Communication** — Establishes and manages network connections for data exchange
- **File Transfer** — Supports sending and receiving files of varying sizes
- **Middlebox Interception** — Intercepts and inspects in-flight network traffic
- **Traffic Analysis** — Analyzes captured data for patterns, performance metrics, and anomalies
- **Visualization** — Presents analysis results through an HTML-based interface
- **Logging** — Maintains detailed logs for debugging and auditing

---

## 🧪 Testing

Test files are included at the root level:

- `testfile.txt` — Small file for basic transfer tests
- `bigfile.txt` — Large file (~19.5 KB) for stress/performance testing
- `received_file.txt` — Stores the output of received file transfers for verification

---

## 🤝 Contributing

Contributions are welcome! To get started:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License

This project is currently unlicensed. Please contact the repository owner for usage permissions.

---

## 👤 Author

**rprabhat03** — [GitHub Profile](https://github.com/rprabhat03)
