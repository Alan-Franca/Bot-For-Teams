import threading
import time
import logging
from ui.app import app, service
from infrastructure.automator import TeamsAutomator

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def scheduler_loop():
    """Checks for pending messages every 30 seconds."""
    automator = TeamsAutomator()
    logging.info("Scheduler started.")
    
    while True:
        try:
            pending = service.get_pending_due_messages()
            for msg in pending:
                logging.info(f"Processing message {msg.id} for {msg.recipients}")
                recipient = msg.recipients[0] 
                
                try:
                    automator.send_message(recipient, msg.content)
                    service.mark_sent(msg.id)
                except Exception as e:
                    logging.error(f"Error sending message: {e}")
                    service.mark_failed(msg.id)
                    
            time.sleep(30)
        except Exception as e:
            logging.error(f"Scheduler loop error: {e}")
            time.sleep(30)

if __name__ == "__main__":
    scheduler_thread = threading.Thread(target=scheduler_loop, daemon=True)
    scheduler_thread.start()
    
    print("Starting Web Interface at http://localhost:5000")
    app.run(debug=False, port=5000, use_reloader=False) 
