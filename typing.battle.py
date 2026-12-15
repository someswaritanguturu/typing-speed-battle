
import random
import time

print("=" * 45)
print("          TYPING SPEED BATTLE")
print("=" * 45)

sentences = [
    "Python is a powerful programming language",
    "Practice makes a person perfect",
    "Learning new skills creates opportunities",
    "Consistency is the key to success",
    "Never stop learning and improving yourself",
    "Data analytics helps businesses make decisions"
]

player = input("\nEnter your name: ")

sentence = random.choice(sentences)

print("\nYour challenge:")
print(sentence)

print("\nYou have 30 seconds!")
input("Press ENTER when you are ready...")

start_time = time.time()

typed_text = input("\nStart typing: ")

end_time = time.time()

time_taken = end_time - start_time

# Calculate words per minute
words = len(typed_text.split())
wpm = (words / time_taken) * 60

# Calculate accuracy
correct = 0

for i in range(min(len(typed_text), len(sentence))):
    if typed_text[i] == sentence[i]:
        correct += 1

if len(typed_text) > 0:
    accuracy = (correct / len(typed_text)) * 100
else:
    accuracy = 0

# Performance rating
print("\n" + "=" * 45)
print("             GAME RESULTS")
print("=" * 45)

print("Player:", player)
print("Time taken:", round(time_taken, 2), "seconds")
print("Words typed:", words)
print("Typing speed:", round(wpm, 2), "WPM")
print("Accuracy:", round(accuracy, 2), "%")

if wpm >= 40 and accuracy >= 90:
    print("Rating: Excellent! 🏆")
elif wpm >= 25:
    print("Rating: Good! 🌟")
else:
    print("Rating: Keep Practicing! 💪")

print("\nThanks for playing!")
