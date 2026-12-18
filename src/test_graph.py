from src.graph import graph

result = graph.invoke({
    "question": "Where is my order?",
    "intent": "",
    "answer": "",
    "customer_email": "rahul@gmail.com"
})

print("\nCustomer Question:", result["question"])
print("Selected Agent:", result["intent"])
print("Agent Response:", result["answer"])