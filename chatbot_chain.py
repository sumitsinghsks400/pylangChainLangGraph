from langchain_core.output_parsers import StrOutputParser

from db_service import search_courses
from rag_service import retrieve_documents
from prompt import get_student_prompt
from llm_provider import get_llm

# =============================================
# LLM
# =============================================

llm = get_llm()

# =============================================
# PROMPT
# =============================================

prompt = get_student_prompt()

# =============================================
# FORMAT COURSES
# =============================================

def format_courses(courses):

    if not courses:

        return "No matching courses found."

    result = []

    for course in courses:

        result.append(
            f"""
Course Code: {course['course_code']}

Course Name: {course['course_name']}

Description: {course['description']}

Duration: {course['duration']}

Fee: ₹{course['fee']}

Eligibility: {course['eligibility']}

Mode: {course['mode']}
"""
        )

    return "\n".join(result)

# =============================================
# COURSE DATABASE SEARCH
# =============================================

def get_course_data(question_lower):

    keywords = [
        "python",
        "data science",
        "generative ai",
        "artificial intelligence",
        "machine learning",
        "course",
        "courses",
        "fee",
        "fees",
        "price",
        "duration",
        "eligibility",
        "online",
        "classroom"
    ]

    found_keywords = []

    for keyword in keywords:

        if keyword in question_lower:

            found_keywords.append(
                keyword
            )

    # No course-related keyword
    if not found_keywords:

        return "No course database lookup required."

    courses = []

    for keyword in found_keywords:

        results = search_courses(
            keyword
        )
        courses.extend(results)

    return format_courses(courses)

# =============================================
# RAG CONTEXT
# =============================================

def get_rag_context(question):

    documents = retrieve_documents(
        question
    )

    if not documents:

        return "No relevant information found."

    context = []

    for document in documents:

        source = document.metadata.get(
            "source",
            "Unknown"
        )

        context.append(
            f"""
Source: {source}
Content: {document.page_content}
"""
        )

    return "\n".join(context)

# =============================================
# ASK QUESTION
# =============================================

def ask_question(question):

    # -----------------------------------------
    # STEP 1: COURSE DATABASE CALL
    # -----------------------------------------

    course_data = get_course_data(
        question.lower()
    )

    # -----------------------------------------
    # STEP 2: RAG CALL
    # -----------------------------------------

    rag_context = get_rag_context(
        question
    )

    # -----------------------------------------
    # STEP 3: CREATE LANGCHAIN CHAIN
    # -----------------------------------------

    chain = (

        prompt

        | llm

        | StrOutputParser()
    )

    # -----------------------------------------
    # STEP 4: INVOKE CHAIN
    # -----------------------------------------

    response = chain.invoke({
        "database_context": course_data,
        "rag_context": rag_context,
        "question": question,
    })

    return response