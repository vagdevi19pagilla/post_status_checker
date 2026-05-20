# Port Status Checker
# This program checks whether a specific port on a given host is open or closed.

import socket

def check_port(host, port):
    """
    Checks if the given port on the specified host is open or closed.
    Returns True if open, False if closed.
    """
    try:
        # Create a socket object
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)  # Timeout after 2 seconds

        # Attempt to connect to the host and port
        result = sock.connect_ex((host, port))

        # Close the socket
        sock.close()

        # If result is 0, the port is open
        if result == 0:
            return True
        else:
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def main():
    print("=== Port Status Checker ===")

    # Take host and port as input
    host = input("Enter the host (e.g., localhost, 127.0.0.1, google.com): ")
    port = int(input("Enter the port number to check: "))

    # Check the port status
    if check_port(host, port):
        print(f"Port {port} on {host} is OPEN.")
    else:
        print(f"Port {port} on {host} is CLOSED.")


if __name__ == "__main__":
    main()