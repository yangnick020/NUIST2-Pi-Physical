import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

GREEN_LED = 17
RED_LED = 18

GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)

GPIO.output(GREEN_LED, GPIO.LOW)
GPIO.output(RED_LED, GPIO.LOW)

def led_feedback(is_correct):
    if is_correct:
        GPIO.output(GREEN_LED, GPIO.HIGH)
        time.sleep(1)
        GPIO.output(GREEN_LED, GPIO.LOW)
    else:
        GPIO.output(RED_LED, GPIO.HIGH)
        time.sleep(1)
        GPIO.output(RED_LED, GPIO.LOW)

def quiz_with_led():
    print("Welcome to the Python Quiz (with LED Feedback)!")
    print("Answer the following questions (type a/b/c/d/e):\n")

    questions = [
        "1) Which of the following is NOT a python data type?\na) rational\nd) string\ne) bool",
        ]

    answers = ["c"]
    score = 0

    for i in range(len(questions)):
        user_answer = input(questions[i] + "\nYour answer: ").strip().lower()
        if user_answer not in ["a", "b", "c", "d", "e"]:
            print(" Invalid input! Please enter a/b/c/d/e")
            continue

    if user_answer == answers[i]:
        print(" Correct!")
        score += 1
        led_feedback(True)
    else:
        print(" Incorrect!")
        led_feedback(False)
    print("_" * 40 + "\n")

    print("=====================")
    print("Quiz completed!")
    print(f"Final Score: {score}/{len(questions)}")
    print("=====================")

    GPIO.cleanup()

if __name__ == "__main__":
    try:
        quiz_with_led()
    except KeyboardInterrupt:
        GPIO.cleanup()
        print("\nQuiz stopped by user.")



