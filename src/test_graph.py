from src.graph import graph

question = "Where is my order?"

result = graph.invoke({
    "question": question,
    "intent": "",
    "answer": ""
})

print("\nCustomer Question:", result["question"])
print("Selected Agent:", result["intent"])
print("Agent Response:", result["answer"])
