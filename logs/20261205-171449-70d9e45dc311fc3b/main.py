def uses_only(word, available):
    if set(word)<=set(available):
      return True
    return False

def uses_all(word, required):
  if set(required)<=set(word):
    return True
  return False


word = input().lower()
letters = input().lower()
print(uses_only(word, letters))
print(uses_all(word, letters))