import re
from collections import Counter

def calculatecosinesimilarity(vector1, vector2):
    """
    Calculate the cosine similarity between two vectors.
    
    Args:
    vector1 (dict): The first vector.
    vector2 (dict): The second vector.
    
    Returns:
    float: The cosine similarity between the two vectors.
    """
    # Calculate the dot product
    dot_product = sum(vector1.get(word, 0) * vector2.get(word, 0) for word in set(vector1) | set(vector2))
    
    # Calculate the magnitude of each vector
    magnitude1 = sum(val  2 for val in vector1.values())  0.5
    magnitude2 = sum(val  2 for val in vector2.values())  0.5
    
    # Calculate the cosine similarity
    cosinesimilarity = dotproduct / (magnitude1  magnitude2) if magnitude1  magnitude2 != 0 else 0
    
    return cosine_similarity

def preprocess_text(text):
    """
    Preprocess the text by converting it to lowercase, removing punctuation, and tokenizing it.
    
    Args:
    text (str): The text to preprocess.
    
    Returns:
    list: The preprocessed text as a list of words.
    """
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    
    return words

def calculatewordfrequencies(text):
    """
    Calculate the word frequencies in the text.
    
    Args:
    text (list): The preprocessed text as a list of words.
    
    Returns:
    dict: The word frequencies as a dictionary.
    """
    word_frequencies = Counter(text)
    
    return word_frequencies

def rankresumes(jobdescription, resumes):
    """
    Rank the resumes based on their similarity scores.
    
    Args:
    job_description (str): The job description.
    resumes (list): The list of resumes.
    
    Returns:
    list: The ranked resumes.
    """
    # Preprocess the job description
    jobdescriptionwords = preprocesstext(jobdescription)
    jobdescriptionfrequencies = calculatewordfrequencies(jobdescriptionwords)
    
    # Initialize the ranked resumes list
    ranked_resumes = []
    
    # Iterate over the resumes
    for resume in resumes:
        # Preprocess the resume
        resumewords = preprocesstext(resume)
        resumefrequencies = calculatewordfrequencies(resumewords)
        
        # Calculate the cosine similarity
        cosinesimilarity = calculatecosinesimilarity(jobdescriptionfrequencies, resumefrequencies)
        
        # Append the resume and its similarity score to the ranked resumes list
        rankedresumes.append((resume, cosinesimilarity))
    
    # Sort the ranked resumes list in descending order of similarity scores
    ranked_resumes.sort(key=lambda x: x[1], reverse=True)
    
    return ranked_resumes

Example usage
job_description = "We are seeking a skilled Python developer with experience in machine learning and data science."
resumes = [
    "I am a Python developer with 5 years of experience in machine learning and data science.",
    "I am a Java developer with 3 years of experience in web development.",
    "I am a Python developer with 2 years of experience in machine learning and data science.",
    "I am a data scientist with 10 years of experience in machine learning and data science.",
    "I am a Python developer with 1 year of experience in web development."
]

rankedresumes = rankresumes(job_description, resumes)

Print the top 3 candidates
print("Top 3 Candidates:")
for i, (resume, similarity) in enumerate(ranked_resumes[:3]):
    print(f"{i+1}. Resume: {resume}")
    print(f"Similarity Score: {similarity:.2f}")
    print()