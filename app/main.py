
import json
import logging
import functions_framework

@functions_framework.http
def hello_http(request):
    try:
        name = request.args.get("name", "World")

        response = {
            "message": f"Hello, {name}!",
            "application": "Harness Python CI/CD",
            "platform": "Google Cloud Run",
            "status": "success"
        }

        return json.dumps(response), 200, {
            "Content-Type": "application/json"
        }

    except Exception:
        logging.exception("Application error")
        return json.dumps({"error": "Internal server error"}), 500, {
            "Content-Type": "application/json"
        }
