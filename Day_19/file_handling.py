# File Handling - Day 19
import json
import re
from collections import Counter
from pathlib import Path


# Write a function which count number of lines and number of words in a text.
## Read obama_speech.txt, michelle_obama_speech.txt, donald_speech.txt, melina_trump_speech.txt
def count_lines_and_words(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        line_count = len(lines)
        word_count = sum(len(line.split()) for line in lines)
    return line_count, word_count


script_dir = Path(__file__).resolve().parent

files = [
    "obama_speech.txt",
    "michelle_obama_speech.txt",
    "donald_speech.txt",
    "melina_trump_speech.txt",
]

for filename in files:
    path = script_dir / filename
    lines, words = count_lines_and_words(path)
    print(f"{filename}: {lines} lines, {words} words")


# Read the countries_data.json data file in data directory, create a function that finds the ten most spoken languages.
def ten_most_spoken_languages(file_path, n=10):
    with open(file_path, "r", encoding="utf-8") as file:
        countries = json.load(file)

    language_counts = Counter(
        language for country in countries for language in country.get("languages", [])
    )

    return [(count, language) for language, count in language_counts.most_common(n)]


print("#" * 70)
script_dir = Path(__file__).resolve().parent
json_path = (
    script_dir / "countries_data.json"
    if (script_dir / "countries_data.json").exists()
    else script_dir / "data" / "countries_data.json"
)

print(ten_most_spoken_languages(json_path, 10))
print(ten_most_spoken_languages(json_path, 3))


# Read the countries_data.json data file in data directory, create a function that creates a list of the ten most populated countries
def most_populated_countries(file_path, n=10):
    with open(file_path, "r", encoding="utf-8") as file:
        countries = json.load(file)

    sorted_countries = sorted(
        countries, key=lambda country: country.get("population", 0), reverse=True
    )

    return [
        {"country": country["name"], "population": country["population"]}
        for country in sorted_countries[:n]
    ]


print("#" * 70)
script_dir = Path(__file__).resolve().parent
json_path = (
    script_dir / "countries_data.json"
    if (script_dir / "countries_data.json").exists()
    else script_dir / "data" / "countries_data.json"
)
print(most_populated_countries(json_path, 10))
print(most_populated_countries(json_path, 3))


# Extract all incoming email addresses as a list from the email_exchange_big.txt file.
def extract_email_addresses(file_path):
    emails = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith("From:"):
                match = re.search(r"[\w\.-]+@[\w\.-]+", line)
                if match:
                    emails.append(match.group(0))

    return list(dict.fromkeys(emails))


script_dir = Path(__file__).resolve().parent
email_file = (
    script_dir / "email_exchanges_big.txt"
    if (script_dir / "email_exchanges_big.txt").exists()
    else script_dir / "data" / "email_exchanges_big.txt"
)

print("#" * 70)
incoming_emails = extract_email_addresses(email_file)
print(incoming_emails[:10])  # Preview first 10 incoming addresses
print("Total count:", len(incoming_emails))


# Find the most common words in the English language. Call the name of your function find_most_common_words, it will take two parameters - a string or a file and a positive integer, indicating the number of words. Your function will return an array of tuples in descending order. Check the output
def find_most_common_words(file_path, n=10):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read().lower()  # Read the file & convert to lowercase
        words = re.findall(r"\b\w+\b", text)  # Extract every word/number token
        word_counts = Counter(words)  # Count how often each token appears

    return [(count, word) for word, count in word_counts.most_common(n)]
    # return word_counts.most_common(n)  # Return top n as (word,count) tuples


print("#" * 70)
script_dir = Path(__file__).resolve().parent
print(find_most_common_words(script_dir / "email_exchanges_big.txt", 10))

print(find_most_common_words(script_dir / "email_exchanges_big.txt", 25))

# Create function fin_most_frequent_words and find
##1. The ten most frequent words in obama_speech.txt
##2. The ten most frequent words in michelle_obama_speech.txt
##3. The ten most frequent words in donald_speech.txt
###4. The ten most frequent words in melina_trump_speech.txt
