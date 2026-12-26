knowledge = {
    "python": "Python is a high-level programming language. It is easy to learn and used in AI, web development and data science.",

    "java": "Java is an object-oriented programming language used to develop software and applications.",

    "c programming": "C is a general-purpose programming language used in system programming.",

    "dbms": "DBMS stands for Database Management System. It is used to store, manage and retrieve data.",

    "sql": "SQL stands for Structured Query Language. It is used to manage databases.",

    "data structure": "Data Structures are ways of organizing and storing data. Examples are arrays, stacks, queues and linked lists.",

    "stack": "A Stack is a linear data structure that follows LIFO (Last In, First Out).",

    "queue": "A Queue is a linear data structure that follows FIFO (First In, First Out).",

    "operating system": "An Operating System manages computer hardware and software resources. Examples are Windows and Linux.",

    "computer network": "A Computer Network connects computers to share information and resources.",

    "artificial intelligence": "Artificial Intelligence is a branch of computer science that enables machines to perform tasks requiring human-like intelligence.",

    "html": "HTML stands for HyperText Markup Language. It creates the structure of web pages.",

    "css": "CSS stands for Cascading Style Sheets. It is used to design and style web pages.",

    "javascript": "JavaScript makes websites interactive.",

    "algorithm": "An Algorithm is a step-by-step procedure used to solve a problem.",

    "software engineering": "Software Engineering is the process of designing, developing, testing and maintaining software."
}


def get_answer(question):

    question = question.lower()

    for keyword, answer in knowledge.items():

        if keyword in question:
            return answer

    return "Sorry! I don't know this answer yet. Please ask another Computer Science question."