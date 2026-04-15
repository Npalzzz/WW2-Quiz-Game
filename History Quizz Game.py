#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════╗
║       WW2 HISTORY QUIZ GAME  🎖️             ║
║     Test your World War II knowledge!        ║
╚══════════════════════════════════════════════╝
"""

import random
import time
import os

# ─────────────────────────────────────────────
#  ANSI COLOR HELPERS
# ─────────────────────────────────────────────
class Color:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"

def c(text, *styles):
    return "".join(styles) + text + Color.RESET

def clear():
    os.system("cls" if os.name == "nt" else "clear")

# ─────────────────────────────────────────────
#  QUESTION BANK
# ─────────────────────────────────────────────
QUESTIONS = {
    "easy": [
        {
            "question": "In what year did World War II begin?",
            "options": ["A) 1935", "B) 1937", "C) 1939", "D) 1941"],
            "answer": "C",
            "fact": "WWII officially began on September 1, 1939, when Nazi Germany invaded Poland."
        },
        {
            "question": "Who was the leader of Nazi Germany during WW2?",
            "options": ["A) Heinrich Himmler", "B) Adolf Hitler", "C) Hermann Göring", "D) Joseph Goebbels"],
            "answer": "B",
            "fact": "Adolf Hitler led Nazi Germany as Führer from 1934 until his suicide on April 30, 1945."
        },
        {
            "question": "Which event brought the United States into WW2?",
            "options": ["A) Fall of France", "B) Battle of Britain", "C) Attack on Pearl Harbor", "D) Invasion of Poland"],
            "answer": "C",
            "fact": "Japan's surprise attack on Pearl Harbor, Hawaii on December 7, 1941 drew the U.S. into the war."
        },
        {
            "question": "What were the Allied powers in WW2?",
            "options": ["A) USA, UK, USSR", "B) Germany, Italy, Japan", "C) France, Spain, Portugal", "D) USA, Germany, Italy"],
            "answer": "A",
            "fact": "The major Allied powers were the USA, UK, and USSR, along with France, China, and many others."
        },
        {
            "question": "What does 'D-Day' refer to?",
            "options": ["A) Germany's surrender", "B) Allied invasion of Normandy", "C) Battle of Stalingrad", "D) Bombing of Hiroshima"],
            "answer": "B",
            "fact": "D-Day (June 6, 1944) was the massive Allied amphibious assault on Nazi-occupied France, turning the tide in Europe."
        },
        {
            "question": "Which country was NOT part of the Axis powers?",
            "options": ["A) Germany", "B) Japan", "C) France", "D) Italy"],
            "answer": "C",
            "fact": "France was actually occupied by Germany. The Axis powers were primarily Germany, Italy, and Japan."
        },
        {
            "question": "In what year did WW2 end?",
            "options": ["A) 1943", "B) 1944", "C) 1945", "D) 1946"],
            "answer": "C",
            "fact": "WW2 ended in 1945 — May 8 (V-E Day) in Europe, and September 2 (V-J Day) in the Pacific."
        },
        {
            "question": "Who was the British Prime Minister for most of WW2?",
            "options": ["A) Neville Chamberlain", "B) Clement Attlee", "C) Anthony Eden", "D) Winston Churchill"],
            "answer": "D",
            "fact": "Winston Churchill became PM in May 1940 and led Britain through most of the war with his famous speeches."
        },
    ],
    "medium": [
        {
            "question": "What was the code name for the German invasion of the Soviet Union?",
            "options": ["A) Operation Overlord", "B) Operation Barbarossa", "C) Operation Sea Lion", "D) Operation Market Garden"],
            "answer": "B",
            "fact": "Operation Barbarossa (June 22, 1941) was the largest military invasion in history — over 3 million Axis troops."
        },
        {
            "question": "The Battle of Midway (1942) was a turning point in which theater of war?",
            "options": ["A) Europe", "B) North Africa", "C) Pacific", "D) Mediterranean"],
            "answer": "C",
            "fact": "The Battle of Midway (June 4–7, 1942) crippled the Japanese navy and shifted momentum in the Pacific to the Allies."
        },
        {
            "question": "What was the Enigma machine?",
            "options": ["A) A German tank", "B) A cipher device used to encode messages", "C) A type of fighter plane", "D) A German submarine"],
            "answer": "B",
            "fact": "Enigma was a German encryption machine. Its code was broken at Bletchley Park by Alan Turing and his team."
        },
        {
            "question": "Which battle is considered the largest tank battle in history?",
            "options": ["A) Battle of El Alamein", "B) Battle of the Bulge", "C) Battle of Kursk", "D) Battle of Stalingrad"],
            "answer": "C",
            "fact": "The Battle of Kursk (July–August 1943) involved over 6,000 tanks and effectively ended Germany's offensive capability in the East."
        },
        {
            "question": "What was the Manhattan Project?",
            "options": ["A) Allied invasion of Italy", "B) Plan to liberate France", "C) U.S. program to develop the atomic bomb", "D) Strategic bombing of Germany"],
            "answer": "C",
            "fact": "The Manhattan Project secretly developed the first nuclear weapons, leading to the bombings of Hiroshima and Nagasaki in 1945."
        },
        {
            "question": "Which German general was known as 'The Desert Fox'?",
            "options": ["A) Erich von Manstein", "B) Erwin Rommel", "C) Heinz Guderian", "D) Wilhelm Keitel"],
            "answer": "B",
            "fact": "Erwin Rommel earned the nickname 'Desert Fox' for his brilliant tactics commanding the Afrika Korps in North Africa."
        },
        {
            "question": "What was the Holocaust?",
            "options": ["A) The bombing of Dresden", "B) Nazi Germany's systematic genocide of Jews and others", "C) The firebombing of Tokyo", "D) Stalin's purges of Soviet officers"],
            "answer": "B",
            "fact": "The Holocaust was the Nazi genocide that killed approximately 6 million Jews and millions of others including Roma, disabled people, and political prisoners."
        },
        {
            "question": "Operation Market Garden was an Allied attempt to cross which river?",
            "options": ["A) Rhine", "B) Seine", "C) Danube", "D) Elbe"],
            "answer": "A",
            "fact": "Operation Market Garden (Sept 1944) attempted to seize bridges over the Rhine in the Netherlands but ultimately failed at Arnhem."
        },
    ],
    "hard": [
        {
            "question": "What was the name of the Allied deception plan before D-Day?",
            "options": ["A) Operation Mincemeat", "B) Operation Fortitude", "C) Operation Bodyguard", "D) Operation Torch"],
            "answer": "B",
            "fact": "Operation Fortitude was a massive Allied deception to make Germany think the invasion would be at Pas-de-Calais, not Normandy."
        },
        {
            "question": "How many aircraft carriers did Japan lose at the Battle of Midway?",
            "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
            "answer": "C",
            "fact": "Japan lost 4 fleet carriers (Akagi, Kaga, Sōryū, Hiryū) at Midway — a devastating blow they never fully recovered from."
        },
        {
            "question": "The Wannsee Conference (January 1942) was convened to coordinate what?",
            "options": ["A) The invasion of the USSR", "B) The 'Final Solution' — systematic extermination of Jews", "C) U-boat strategy in the Atlantic", "D) German economic planning"],
            "answer": "B",
            "fact": "The Wannsee Conference brought together senior Nazi officials to coordinate the logistics of the 'Final Solution to the Jewish Question.'"
        },
        {
            "question": "Which U.S. general commanded Allied forces in the Philippines before the fall of Bataan?",
            "options": ["A) George Patton", "B) Dwight Eisenhower", "C) Douglas MacArthur", "D) Omar Bradley"],
            "answer": "C",
            "fact": "MacArthur commanded Allied forces in the Philippines. He famously vowed 'I shall return' when ordered to evacuate to Australia."
        },
        {
            "question": "The Molotov–Ribbentrop Pact was a non-aggression treaty between which two countries?",
            "options": ["A) USSR and Japan", "B) Germany and Italy", "C) USSR and Germany", "D) Italy and Japan"],
            "answer": "C",
            "fact": "Signed in August 1939, the Pact secretly divided Eastern Europe between the USSR and Nazi Germany — shocking the world."
        },
        {
            "question": "Which German battleship was sunk by the Royal Navy in May 1941?",
            "options": ["A) Tirpitz", "B) Graf Spee", "C) Scharnhorst", "D) Bismarck"],
            "answer": "D",
            "fact": "The Bismarck sank HMS Hood before being hunted down and sunk by the Royal Navy on May 27, 1941."
        },
        {
            "question": "What was the approximate death toll of the Battle of Stalingrad?",
            "options": ["A) 100,000", "B) 500,000", "C) 800,000", "D) Nearly 2 million"],
            "answer": "D",
            "fact": "Stalingrad (Aug 1942–Feb 1943) was the deadliest battle in history with an estimated 1.8–2 million total casualties."
        },
        {
            "question": "Which island-hopping campaign targeted Iwo Jima and Okinawa?",
            "options": ["A) Operation Downfall", "B) Operation Cartwheel", "C) Operation Iceberg", "D) Operation Detachment"],
            "answer": "C",
            "fact": "Operation Iceberg was the codename for the invasion of Okinawa (April–June 1945), the largest amphibious assault in the Pacific War."
        },
    ]
}

# ─────────────────────────────────────────────
#  RANK SYSTEM
# ─────────────────────────────────────────────
def get_rank(score, total):
    pct = (score / total) * 100
    if pct == 100:
        return ("Supreme Commander 🌟", Color.YELLOW + Color.BOLD)
    elif pct >= 85:
        return ("General 🎖️", Color.YELLOW)
    elif pct >= 70:
        return ("Colonel 🦅", Color.CYAN)
    elif pct >= 55:
        return ("Captain ⚔️", Color.GREEN)
    elif pct >= 40:
        return ("Sergeant 🪖", Color.BLUE)
    elif pct >= 25:
        return ("Corporal 🔰", Color.MAGENTA)
    else:
        return ("Private 🥾", Color.RED)

# ─────────────────────────────────────────────
#  UI HELPERS
# ─────────────────────────────────────────────
def print_banner():
    clear()
    print(c("""
╔══════════════════════════════════════════════════╗
║   ██╗    ██╗██╗    ██╗██████╗     ██████╗        ║
║   ██║    ██║██║    ██║╚════██╗   ██╔═══██╗       ║
║   ██║ █╗ ██║██║ █╗ ██║  ███╔╝   ██║   ██║       ║
║   ██║███╗██║██║███╗██║██╔══╝    ██║▄▄ ██║       ║
║   ╚███╔███╔╝╚███╔███╔╝███████╗  ╚██████╔╝       ║
║    ╚══╝╚══╝  ╚══╝╚══╝ ╚══════╝   ╚══▀▀═╝        ║
║         HISTORY QUIZ  🎖️  Are you ready?        ║
╚══════════════════════════════════════════════════╝
""", Color.YELLOW, Color.BOLD))

def print_separator():
    print(c("─" * 52, Color.MAGENTA))

def countdown(seconds=3):
    print()
    for i in range(seconds, 0, -1):
        print(c(f"  Starting in {i}...", Color.CYAN), end="\r")
        time.sleep(1)
    print()

def ask_question(q, number, total, time_limit):
    print_separator()
    print(c(f"  Question {number}/{total}", Color.CYAN, Color.BOLD))
    print()
    print(c(f"  {q['question']}", Color.WHITE, Color.BOLD))
    print()
    for opt in q["options"]:
        print(c(f"    {opt}", Color.CYAN))
    print()

    # Timer
    start = time.time()
    try:
        answer = input(c(f"  ⏱  You have {time_limit}s → Your answer (A/B/C/D): ", Color.YELLOW)).strip().upper()
    except KeyboardInterrupt:
        return None, 0

    elapsed = time.time() - start
    remaining = time_limit - elapsed

    if remaining <= 0:
        print(c("\n  ⏰ Time's up!", Color.RED, Color.BOLD))
        return None, 0

    return answer, remaining

def show_result(correct, user_answer, correct_answer, fact):
    if correct:
        print(c("\n  ✅ CORRECT!", Color.GREEN, Color.BOLD))
    else:
        if user_answer is None:
            print(c(f"\n  ❌ Times up! The answer was {correct_answer}.", Color.RED, Color.BOLD))
        else:
            print(c(f"\n  ❌ Wrong! The answer was {correct_answer}.", Color.RED, Color.BOLD))
    print(c(f"\n  📜 Did you know? {fact}", Color.MAGENTA))
    print()
    input(c("  Press Enter to continue...", Color.CYAN))

def show_final_score(score, total, difficulty, time_taken):
    rank, rank_color = get_rank(score, total)
    pct = int((score / total) * 100)
    clear()
    print_separator()
    print(c("\n  ════ MISSION DEBRIEF ════\n", Color.YELLOW, Color.BOLD))
    print(c(f"  Difficulty  : {difficulty.upper()}", Color.CYAN))
    print(c(f"  Score       : {score} / {total}  ({pct}%)", Color.WHITE, Color.BOLD))
    print(c(f"  Time taken  : {int(time_taken)}s", Color.WHITE))
    print()
    print(c(f"  Your Rank   : {rank}", rank_color, Color.BOLD))
    print()

    # Score bar
    filled = int((score / total) * 30)
    bar = "█" * filled + "░" * (30 - filled)
    print(c(f"  [{bar}]", Color.GREEN if pct >= 60 else Color.RED))
    print()
    print_separator()

# ─────────────────────────────────────────────
#  DIFFICULTY SELECTION
# ─────────────────────────────────────────────
def choose_difficulty():
    print(c("\n  Choose your difficulty:\n", Color.WHITE, Color.BOLD))
    print(c("    [1] 🟢 Easy    — Perfect if you're new to WW2 history", Color.GREEN))
    print(c("    [2] 🟡 Medium  — For history enthusiasts", Color.YELLOW))
    print(c("    [3] 🔴 Hard    — For WW2 experts only!", Color.RED))
    print(c("    [4] 🎲 Random  — Mix of all difficulties", Color.CYAN))
    print()

    while True:
        choice = input(c("  Your choice (1-4): ", Color.YELLOW)).strip()
        if choice == "1": return "easy", 30
        elif choice == "2": return "medium", 25
        elif choice == "3": return "hard", 20
        elif choice == "4": return "random", 25
        else: print(c("  Please enter 1, 2, 3, or 4.", Color.RED))

def choose_question_count():
    print(c("\n  How many questions? (5 / 8 / 10): ", Color.YELLOW), end="")
    while True:
        choice = input().strip()
        if choice in ["5", "8", "10"]:
            return int(choice)
        print(c("  Enter 5, 8, or 10: ", Color.RED), end="")

# ─────────────────────────────────────────────
#  MAIN GAME LOOP
# ─────────────────────────────────────────────
def play_game():
    print_banner()

    name = input(c("  Enter your name, soldier: ", Color.CYAN)).strip() or "Soldier"
    print(c(f"\n  Welcome, {name}! Let's test your WW2 knowledge.\n", Color.GREEN, Color.BOLD))

    difficulty, time_limit = choose_difficulty()
    num_questions = choose_question_count()

    # Build question pool
    if difficulty == "random":
        pool = []
        for d in ["easy", "medium", "hard"]:
            pool.extend(QUESTIONS[d])
    else:
        pool = QUESTIONS[difficulty][:]

    random.shuffle(pool)
    selected = pool[:num_questions]

    print(c(f"\n  {num_questions} questions — {time_limit}s each — Good luck!\n", Color.MAGENTA))
    countdown(3)

    score = 0
    game_start = time.time()

    for i, q in enumerate(selected, 1):
        clear()
        print(c(f"\n  🎖️  WW2 QUIZ  |  {name}  |  Score: {score}/{i-1}  |  Difficulty: {difficulty.upper()}\n", Color.YELLOW))
        user_answer, _ = ask_question(q, i, num_questions, time_limit)
        correct = user_answer == q["answer"]
        if correct:
            score += 1
        show_result(correct, user_answer, q["answer"], q["fact"])

    total_time = time.time() - game_start
    show_final_score(score, num_questions, difficulty, total_time)

    # Play again?
    again = input(c("  Play again? (y/n): ", Color.CYAN)).strip().lower()
    if again == "y":
        play_game()
    else:
        print(c(f"\n  Thanks for playing, {name}! Stay curious about history. 🎖️\n", Color.YELLOW, Color.BOLD))

# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print(c("\n\n  Game interrupted. See you on the battlefield!\n", Color.YELLOW))