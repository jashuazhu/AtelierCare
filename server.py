import socket

def send_alert(target_ip, medicine_name):
    PORT = 5005
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((target_ip, PORT))
            s.sendall(medicine_name.encode('utf-8'))
            print("Alert sent successfully!")
    except Exception as e:
        print(f"Failed to send alert: {e}")

# Example Usage
target_ip = '192.168.1.169' # Change this to Machine B's IP
send_alert(target_ip, "Aspirin - 1 Tablet")