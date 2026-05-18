"""
IS 303 - A03
Elise Osmun

Description:
This program caclulates total playtime, finds the longest song, filters songs by genre, and counts songs under 120 seconds.

Inputs:
- song name (string)
- song genre (string)
- song length in seconds (float)

Processes:
- calculate total playtime (convert to minutes + seconds)
- find the MAX length of a song in the playlist
- filter by genre (ie pop, country, gospel)
- count songs <120 seconds

Outputs:
- total playtime
- longest song
- lists of songs filtered by genre
- count of songs <120 seconds

"""

playlist = int(input("How many songs are in your playlist? "))
songs = []

for i in range(playlist):
    print(f"\nSong #{i+1}")
    name = input("Song name: ").capitalize()
    length = float(input("Song length in seconds: "))
    genre = input("Genre: ").lower()
    songs.append({"name": name, "genre": genre, "length": length})

print("Done processing!")

total_time = 0
for song in songs:
    total_time += song["length"]

longest_song = songs[0]
for song in songs:
    if song["length"] > longest_song["length"]:
        longest_song = song

pop_songs = []
country_songs = []
gospel_songs = []
for song in songs:
    if song["genre"] == "pop":
        pop_songs.append(song["name"])
    elif song["genre"] == "country":
        country_songs.append(song["name"])
    elif song["genre"] == "gospel":
        gospel_songs.append(song["name"])

short_songs = []
for song in songs:
    if song["length"] < 120:
        short_songs.append(song["name"])

print(f"\nPLAYLIST SUMMARY:")
print(f"Total playlist time: {total_time} seconds")
print(f"Longest song: {longest_song['name']}")
print(f"Pop songs: {pop_songs}")
print(f"Country songs: {country_songs}")
print(f"Gospel songs: {gospel_songs}")
print(f"Short songs (<120s): {short_songs}")