import socket
import ctypes  # To create the Windows popup

def start_wearable_receiver():
    # Define connection details
    # '0.0.0.0' means listen to any connection on the local network
    HOST = '0.0.0.0' 
    PORT = 5005 

    # Create a TCP Socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Wearable Simulator is active. Waiting for medicine alerts on port {PORT}...")

        while True:
            # Wait for a connection
            conn, addr = s.accept()
            with conn:
                print(f"Connection received from: {addr}")
                data = conn.recv(1024)
                if data:
                    medicine_msg = data.decode('utf-8')
                    print(f"ALERT RECEIVED: {medicine_msg}")
                    
                    # Trigger a Windows Message Box (Style 0: OK button, Style 48: Warning Icon)
                    ctypes.windll.user32.MessageBoxW(0, f"Time to take your medicine:\n{medicine_msg}", "Elder Care Alert", 48)

if __name__ == "__main__":
    start_wearable_receiver()