# 🛡️ Automotive CAN Bus Intrusion Detection System (IDS)

This project is a Python-based Intrusion Detection System designed to monitor a simulated automotive Controller Area Network (CAN bus) and detect malicious activity in real-time.



## Features
- **Real-Time Monitoring**: Actively listens to a CAN bus interface for all traffic.
- **Rule-Based Detection**: Uses a defined set of malicious message IDs to identify threats.
- **Instant Alerts**: Prints clear, immediate alerts to the console upon detecting an attack.
- **Simulated Environment**: Works with the ICSim Instrument Cluster Simulator to provide a safe and realistic testing environment.

## How to Use

1.  **Prerequisites**: Ensure you have a working Linux environment with a `vcan` interface and all necessary tools (`can-utils`, `ICSim`, `python3-can`).

2.  **Start the CAN Simulation** (in separate terminals):
    ```bash
    # Terminal 1: Start the virtual CAN interface
    sudo ip link set up vcan0

    # Terminal 2: Start the ICSim dashboard
    ./icsim vcan0

    # Terminal 3: Start the controller
    ./controls vcan0
    ```

3.  **Run the IDS**:
    In a new terminal, navigate to this project's directory and run the script:
    ```bash
    python3 ids.py
    ```

4.  **Simulate an Attack**:
    To test the IDS, send a malicious packet with a blacklisted ID (`0x123`):
    ```bash
    cansend vcan0 123#DEADBEEF
    ```

## Tools & Technologies
- **Language**: Python
- **Libraries**: python-can
- **Simulation**: ICSim (Instrument Cluster Simulator)
- **Environment**: Linux (WSL2), `vcan` virtual CAN interface

