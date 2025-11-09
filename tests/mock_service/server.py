"""Simple mock HTTP server for integration testing."""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json


class MockBookingHandler(BaseHTTPRequestHandler):
    """Mock handler for booking service requests."""
    
    def do_GET(self):
        """Handle GET requests."""
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        """Handle POST requests."""
        if self.path == "/auth":
            # Mock authentication endpoint
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            response = {"token": "mock-token-123", "status": "authenticated"}
            self.wfile.write(json.dumps(response).encode())
        
        elif self.path == "/courts/search":
            # Mock court search endpoint
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            response = {
                "courts": [
                    {
                        "id": "court-1",
                        "name": "Court 1",
                        "available_slots": [
                            {"time": "18:00", "duration": 60}
                        ]
                    }
                ]
            }
            self.wfile.write(json.dumps(response).encode())
        
        elif self.path == "/bookings":
            # Mock booking creation endpoint
            self.send_response(201)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            response = {
                "booking_id": "booking-123",
                "status": "confirmed",
                "confirmation_code": "ABC123"
            }
            self.wfile.write(json.dumps(response).encode())
        
        else:
            self.send_response(404)
            self.end_headers()


def run_server(port=8080):
    """Run the mock server."""
    server_address = ("", port)
    httpd = HTTPServer(server_address, MockBookingHandler)
    print(f"Mock booking service running on port {port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()
