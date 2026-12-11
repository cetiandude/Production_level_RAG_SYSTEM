import os
from pathlib import Path

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    CharacterTextSplitter,
    TokenTextSplitter,
    MarkdownHeaderTextSplitter,
    Language,
    )
from langchain_core.documents import Document
from dotenv import load_dotenv

#Base_dir = Path(__file__).resolve().parent.parent/".env"

load_dotenv()

# Sample documents for testing
SAMPLE_TEXT = """# Introduction to Machine Learning

Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.

## Types of Machine Learning

### Supervised Learning
Supervised learning uses labeled data to train models. The algorithm learns to map inputs to outputs based on example input-output pairs.

Common algorithms include:
- Linear Regression
- Decision Trees
- Neural Networks

### Unsupervised Learning
Unsupervised learning finds hidden patterns in unlabeled data. The algorithm discovers structure without predefined labels.

Common algorithms include:
- K-Means Clustering
- Principal Component Analysis
- Autoencoders

## Applications

Machine learning is used in many fields:
1. Image recognition
2. Natural language processing
3. Recommendation systems
4. Fraud detection
5. Autonomous vehicles
""".strip()

SAMPLE_CODE = '''
def quicksort(arr):
    """
    Quicksort implementation in Python.
    Time complexity: O(n log n) average, O(n²) worst case.
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + middle + quicksort(right)


def binary_search(arr, target):
    """
    Binary search implementation.
    Requires sorted array.
    Time complexity: O(log n)
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
'''
def recursive_splitter():
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 250,
        chunk_overlap = 50,
        separators=["/n/n","/n"," ",""]
    )

    chunks = splitter.split_text(SAMPLE_TEXT)
    print(f"orginal_length: {len(SAMPLE_TEXT)}")

    print(f"Number of chunks : {len(chunks)}")
    print(f"chunk size : {[len(c) for c in chunks]}")
    print(f"First chunk preview :\n{chunks[0][:200]}")

def chunk_size_comparision():
    sizes = [250,300,100]

    for size in sizes:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size = size,
            chunk_overlap = size//5,#20% overlap
            #separators=["/n/n","/n"," ",""]
        )
    
        chunks = splitter.split_text(SAMPLE_TEXT)
        print(f"size{size} :{[len(c)for c in chunks]}chunks")


def overlap_importance():
    text ="Sunless is a outskirt live in slum city called America.where sunless live? " * 10

    without_overlap = RecursiveCharacterTextSplitter(chunk_size = 50 , chunk_overlap = 0) 
    with_overlap = RecursiveCharacterTextSplitter(chunk_size = 50 , chunk_overlap = 20)

    chunks_without_overlap = without_overlap.split_text(text)
    chunks_with_overlap = with_overlap.split_text(text)

    print("chunks_without_overlap")
    print(f"chunk 1 end ....{chunks_without_overlap[0][-20:]}")
    print(f"chunk 2 start ...{chunks_without_overlap[1][:50]}....")

    print("With_overlap")
    print(f"chunk 1 end ....{chunks_with_overlap[0][-20:]}")
    print(f"chunk 2 start ...{chunks_with_overlap[1][:50]}....")

def markdown_splitter():
    headers_to_consider = [
        ('#','h1'),
        ('##','h2'),
        ('###','h3')
    ]
    splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_consider)
    chunks = splitter.split_text(SAMPLE_TEXT)

    print(f"chunks structure : \n{[c for c in chunks]}")


def code_splitter():
    python_splitter = RecursiveCharacterTextSplitter.from_language(
        language=Language.PYTHON,
        chunk_size = 500,
        chunk_overlap = 50
    )
    chunks = python_splitter.split_text(SAMPLE_CODE)
    print(f"original Lenght {len(SAMPLE_CODE)} of sample_code")
    for i ,chunk in enumerate(chunks):
        print(f"\n chunk {i}{len(chunk)} chars.")
        print(chunk[:150]+"......" if len(chunk) > 150 else chunk)





if __name__ == "__main__":
    #print("==========Recursive Text Splitter==================")
    #recursive_splitter()
    #chunk_size_comparision()
    #overlap_importance()
    # markdown_splitter()
    #code_splitter()