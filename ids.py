import can

def main():
    """
    Monitors a CAN bus for suspicious messages and prints alerts.
    """
    # Define a simple ruleset. We'll flag messages with these specific IDs.
    malicious_ids = {
        0x123: "Unauthorized Brake Command",
        0x456: "Engine RPM Spoofing Attack"
    }

    print("🛡️  CAN Bus Intrusion Detection System - Running...")
    print("Monitoring vcan0 for malicious traffic...")

    try:
        # Connect to the virtual CAN bus
        bus = can.interface.Bus(channel='vcan0', bustype='socketcan')

        # Loop forever, reading messages from the bus
        for msg in bus:
            # Check if the message ID is in our malicious list
            if msg.arbitration_id in malicious_ids:
                # If it is, we have an incident!
                threat_description = malicious_ids[msg.arbitration_id]
                print(f"\n🚨 ALERT! Malicious message detected!")
                print(f"  > Description: {threat_description}")
                print(f"  > Message ID:  {hex(msg.arbitration_id)}")
                print(f"  > Data:        {msg.data.hex().upper()}")

    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n✅ IDS stopped by user. Exiting.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()

