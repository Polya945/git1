import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import random

sp = spotipy.Spotify(client_credentials_manager=SpotifyClientCredentials())


def get_albums(author):
    """
    Letölti a megadott név alapján az előadó albumamainak nevét.
    """
    results = sp.search(q=author, limit=50, type='album')
    
    return results


def searach(author):
    """
    A felesleges címeket törli. (valamiért nem csak az eredetileg megadott előadó albumainak címét listázza ki, hanem mellérak pár randomot is)
    """
    data = get_albums(author)
    albums = []

    for album in data['albums']['items']:
        for band in album['artists']:
            if band['name'].lower() == author.lower():
                albums.append(album['name'])
                break
    
    return albums


def random_guess(author):
    """
    Az albumcímek közül választ egyet véletlenszerűen.
    """
    titles = searach(author)

    if len(titles) == 0:
        print("Nem található album, vagy rosszul adtad meg az előadó nevét")
        return None
    
    return random.choice(titles)
    

def hide_word(title):
    """
    Elrejti a véletlenszerű albumcím leghosszabb szavát
    """
    words = title.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word

    hidden_word = "_" * len(longest)
    hidden_title = title.replace(longest, hidden_word)

    return hidden_title, longest


def main():
    print('A program a megadott előadó albumait letölti, majd ezek közül választ egyet véletlenszűen.')
    print('A véletlenszerű album leghosszabb szavát elrejti, ezt ki kell találni.')
    author = input('Add meg a kedvenc előadódat: ')
    title = random_guess(author)

    hidden, solution = hide_word(title)

    print(f"Album címe (rejtve): {hidden}")
    guess = input("Találd ki a hiányzó szót! Tipp: ")

    if guess == solution.lower():
        print("Helyes válasz")
    else:
        print(f"Nem talált, a válasz: {solution}")


main()
