def get_word_count(text:str) -> int:
    return len(text.split())

def get_letter_count(text:str) -> dict:
    letters = {}
    for char in text.lower():
        if char in letters:
            letters[char] += 1
        else: 
            letters[char] = 1
    return letters

def sort_letter_count(letters:dict) -> dict:
    return dict(sorted(letters.items(), reverse=True , key=lambda item: item[1]))