# Simple chatbot for classifying customer queries

def classify_message(message: str) -> str:
    message = message.lower()

    if "order" in message or "track" in message or "delivery" in message:
        return "Order Tracking"
    elif "return" in message or "refund" in message:
        return "Returns"
    elif "cash on delivery" in message or "cod" in message or "payment" in message:
        return "Payment Options"
    else:
        return "General Inquiry"

# Example usage
messages = [
    "Where is my order?",
    "I want to return a product",
    "Do you have cash on delivery?",
    "What are your store timings?"
]

for msg in messages:
    print(f"Message: {msg}")
    print(f"Category: {classify_message(msg)}\n")
