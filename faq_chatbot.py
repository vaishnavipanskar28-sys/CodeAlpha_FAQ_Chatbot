from difflib import get_close_matches

# FAQ data
faq_data = {
    "What is your return policy?":
        "You can return products within 30 days of purchase.",

    "How can I track my order?":
        "You can track your order using the tracking link sent to your email.",

    "Do you provide cash on delivery?":
        "Yes, cash on delivery is available for selected locations.",

    "How do I contact customer support?":
        "You can contact customer support at support@example.com.",

    "What payment methods are accepted?":
        "We accept credit cards, debit cards, UPI, and net banking.",

    "How long does delivery take?":
        "Delivery usually takes 3–7 business days."
}

questions = list(faq_data.keys())

def chatbot_response(user_input):

    user_input = user_input.lower()

    match = get_close_matches(
        user_input,
        [q.lower() for q in questions],
        n=1,
        cutoff=0.4
    )

    if match:
        matched_question = questions[
            [q.lower() for q in questions].index(match[0])
        ]
        return faq_data[matched_question]

    return "Sorry, I couldn't understand your question."


print("FAQ Chatbot Started")
print("Type 'exit' to stop\n")

while True:

    user_question = input("You: ")

    if user_question.lower() == "exit":
        print("Chatbot stopped.")
        break

    response = chatbot_response(user_question)
    print("Bot:", response)