import streamlit as st
import json
from datetime import datetime

st.title("Sleep Quality & Academic Performance Survey")

# ---------------- QUESTIONS ----------------
questions = [
    {"q": "How often do you feel tired during your classes?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How many hours of sleep do you get on average per night?",
     "opts": [("Less than 4 hours", 3), ("4-5 hours", 2), ("6-7 hours", 1), ("8 or more hours", 0)]},

    {"q": "Do you have difficulty concentrating in lectures?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How frequently do you pull all-nighters to study?",
     "opts": [("Never", 0), ("Once a month", 1), ("Once a week", 2), ("Multiple times a week", 3)]},

    {"q": "Do you feel your academic performance is affected by sleep?",
     "opts": [("Not at all", 0), ("Slightly", 1), ("Moderately", 2), ("Significantly", 3)]},

    {"q": "How often do you wake up in the middle of the night?",
     "opts": [("Never", 0), ("Once a week", 1), ("Several times a week", 2), ("Every night", 3)]},

    {"q": "Do you feel sleepy during the day?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How many caffeinated drinks do you consume daily?",
     "opts": [("None", 0), ("1-2", 1), ("3-4", 2), ("5 or more", 3)]},

    {"q": "Do you feel stressed before exams?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "Do you nap during the day?",
     "opts": [("Never", 0), ("Occasionally", 1), ("Often", 2), ("Daily", 3)]},

    {"q": "How organized is your study schedule?",
     "opts": [("Very organized", 0), ("Somewhat organized", 1), ("Rarely organized", 2), ("Not at all", 3)]},

    {"q": "Do you experience anxiety that affects sleep?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How often do you feel drowsy in the morning?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "Do you use electronic devices before bedtime?",
     "opts": [("Never", 0), ("Occasionally", 1), ("Often", 2), ("Every night", 3)]},

    {"q": "How well do you manage your time for studying and rest?",
     "opts": [("Very well", 0), ("Moderately well", 1), ("Poorly", 2), ("Not at all", 3)]},

    {"q": "Do you skip meals due to academic workload?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How often do you feel irritable because of poor sleep?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "Do you have trouble remembering lecture content?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How often do you feel motivated to study after waking up?",
     "opts": [("Always", 0), ("Often", 1), ("Sometimes", 2), ("Rarely", 3)]},

    {"q": "Do you feel that late-night studying affects your mood?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "How regularly do you go to bed at the same time?",
     "opts": [("Always", 0), ("Mostly", 1), ("Sometimes", 2), ("Rarely", 3)]},

    {"q": "Do you use any sleep aids (medication, supplements)?",
     "opts": [("Never", 0), ("Occasionally", 1), ("Often", 2), ("Regularly", 3)]},

    {"q": "Do you feel sleepy during lectures even after enough sleep?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]},

    {"q": "Do you feel your grades suffer because of sleep issues?",
     "opts": [("Not at all", 0), ("Slightly", 1), ("Moderately", 2), ("Significantly", 3)]},

    {"q": "How often do you review your notes before sleeping?",
     "opts": [("Every night", 0), ("A few times a week", 1), ("Rarely", 2), ("Never", 3)]},

    {"q": "Do you feel mentally exhausted after studying?",
     "opts": [("Never", 0), ("Sometimes", 1), ("Often", 2), ("Always", 3)]}
]

# ---------------- VALIDATION ----------------
def valid_name(name):
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ -'")
    for ch in name:
        if ch not in allowed:
            return False
    return True

def get_state(score):
    if score <= 15:
        return "Excellent sleep quality and excellent academic performance."
    elif score <= 30:
        return "Good sleep quality with good academic performance."
    elif score <= 45:
        return "Moderate sleep quality and moderate academic performance."
    elif score <= 60:
        return "Poor sleep quality with reduced academic performance."
    else:
        return "Very poor sleep quality and significantly lower academic performance."

# ---------------- USER INPUT ----------------
name = st.text_input("Surname and Name")
dob = st.date_input("Date of Birth")
sid = st.text_input("Student ID")

score = 0

answers = []

st.subheader("Survey Questions")

for i, (q, opts, pts) in enumerate(questions):
    choice = st.radio(f"Q{i+1}. {q}", opts)
    score += pts[opts.index(choice)]
    answers.append(choice)

if st.button("Submit Survey"):
    if not valid_name(name):
        st.error("Invalid name format")
    elif not sid.isdigit():
        st.error("Student ID must contain only digits")
    else:
        state = get_state(score)
        st.success(f"Total Score: {score}")
        st.info(state)

        data = {
            "Name": name,
            "DOB": str(dob),
            "Student ID": sid,
            "Score": score,
            "State": state,
            "Answers": answers
        }

        st.download_button(
            "Download Results as JSON",
            data=json.dumps(data, indent=4),
            file_name="sleep_survey_result.json"
        )