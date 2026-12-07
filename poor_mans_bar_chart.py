"""
Creates make-shift bar graph from dicts based on quantity of letter contained in the given sentence
"""


def main():
    """
    Creates a bar graph in the terminal 

    """

    letter_dict = {
        "a": [],
        "b": [],
        "c": [],
        "d": [],
        "e": [],
        "f": [],
        "g": [],
        "h": [],
        "i": [],
        "j": [],
        "k": [],
        "l": [],
        "m": [],
        "n": [],
        "o": [],
        "p": [],
        "q": [],
        "r": [],
        "s": [],
        "t": [],
        "u": [],
        "v": [],
        "w": [],
        "x": [],
        "y": [],
        "z": []
    }

    text = input("Enter a sentence.")

    for letter in text:
        # traverse the sentence.
        if letter in letter_dict:
            # for each instance of a letter put it into the matching dictionary section
            letter_dict[letter].append(letter)

    for i in letter_dict:
        # traverse dict
        if not letter_dict.get(i).count(i) == 0:
            # if there are occurences in this word, print. Don't otherwise
            print(f"{i}: {letter_dict.get(i)}")


main()
