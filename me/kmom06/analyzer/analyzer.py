""" functios for analyzing text"""

def read_file(file):
    """Read file"""
    with open(file, 'r', encoding='UTF-8') as filehandler:
        text = filehandler.read()
        return text

def remove_unwanted_char(text):
    """ Remove unwanted chars from text"""
    chars_to_remove = ["\n", " ", ".", ",", "-"]
    for char in chars_to_remove:
        text = text.replace(char, "")
    return text

def sort_func(tup):
    """sort function"""
    freq = tup[0]
    word = tup[1]
    return (word, freq)

def analyze_lines(file):
    """Analyze text and return number of lines."""
    lines = read_file(file).splitlines()
    nr_of_lines = len(lines)
    return nr_of_lines

def analyze_words(file):
    """Analyze text and return number of words."""
    words = read_file(file)
    list_of_words = words.split()
    return len(list_of_words)

def analyze_letters(file):
    """Analyze text and return number of letters."""
    letters = read_file(file)
    letters = remove_unwanted_char(letters)
    return len(letters)

def analyze_word_frequency(file):
    """Analyze text and return 7 most used words."""
    text = read_file(file)
    words = text.lower().split()
    total_words = analyze_words(file)
    word_counter = {}
    for word in words:
        word =remove_unwanted_char(word)
        if word in word_counter and word.isalpha():
            word_counter[word] += 1
        else:
            word_counter[word] = 1
    word_freq = []
    for word, count in word_counter.items():
        percent = round(count / total_words * 100, 1)
        word_freq.append((word, count, percent))
    results= sorted(word_freq, key=sort_func, reverse=True)
    result=[]
    for word, count, percent in results[:7]:
        result.append(f"{word}: {count} | {percent}%")
    return "\n".join(result)


def analyze_letter_frequency(file):
    """Analyze text and return 7 most used letters."""
    text = read_file(file)
    letters = text.lower()
    total_letters = analyze_letters(file)
    letters_counter = {}
    for letter in letters:
        if letter in letters_counter and letter.isalpha():
            letters_counter[letter] += 1
        else:
            letters_counter[letter] = 1
    letters_freq = []
    for letter, count in letters_counter.items():
        percent = round(count / total_letters * 100, 1)
        letters_freq.append((letter, count, percent))
    results= sorted(letters_freq, key=sort_func, reverse=True)
    result=[]
    for letter, count, percent in results[:7]:
        result.append(f"{letter}: {count} | {percent}%")
    return "\n".join(result)

def analyze_all(file):
    """Analyze text and return all results."""
    lines = analyze_lines(file)
    words = analyze_words(file)
    letters = analyze_letters(file)
    word_frequency = analyze_word_frequency(file)
    letter_frequency = analyze_letter_frequency(file)
    return f"{lines}\n{words}\n{letters}\n{word_frequency}\n{letter_frequency}"

def change_file(file):
    """change file"""
    if file == "phil.txt":
        return "phil.txt"
    return "lorum.txt"
