
import os

def generate_answer(query, context, source):
    answer = context[:300]  # short answer from document
    
    return {
        "answer": f"Based on documents: {answer}",
        "sources": [source]
    }
