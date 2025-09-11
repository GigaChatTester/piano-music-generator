# music_generator.py
# A simple music generator using Python and music21 library

from music21 import stream, note, chord, instrument
import random

class MusicGenerator:
    def __init__(self):
        self.notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
        self.octaves = [3, 4, 5]
        self.durations = [0.25, 0.5, 1, 1.5, 2]  # Quarter note, half note, etc.
        
    def generate_melody(self, num_notes=20):
        """Generate a random melody with specified number of notes"""
        melody = stream.Stream()
        
        # Add piano instrument
        piano = instrument.Piano()
        melody.append(piano)
        
        for _ in range(num_notes):
            # Random note
            pitch = random.choice(self.notes) + str(random.choice(self.octaves))
            duration = random.choice(self.durations)
            
            # Create the note
            n = note.Note(pitch)
            n.duration.quarterLength = duration
            
            # Add to melody
            melody.append(n)
            
        return melody
    
    def generate_chord_progression(self, num_chords=8):
        """Generate a random chord progression"""
        progression = stream.Stream()
        
        # Common chord types
        chord_types = ['major', 'minor', 'diminished', 'augmented']
        
        for _ in range(num_chords):
            # Random root note
            root = random.choice(self.notes) + str(random.choice(self.octaves))
            
            # Create a chord
            typ = random.choice(chord_types)
            if typ == 'major':
                c = chord.Chord([root, note.Note(root).transpose(4).nameWithOctave, note.Note(root).transpose(7).nameWithOctave])
            elif typ == 'minor':
                c = chord.Chord([root, note.Note(root).transpose(3).nameWithOctave, note.Note(root).transpose(7).nameWithOctave])
            elif typ == 'diminished':
                c = chord.Chord([root, note.Note(root).transpose(3).nameWithOctave, note.Note(root).transpose(6).nameWithOctave])
            else:  # augmented
                c = chord.Chord([root, note.Note(root).transpose(4).nameWithOctave, note.Note(root).transpose(8).nameWithOctave])
            
            c.duration.quarterLength = 2  # Half note duration
            
            # Add to progression
            progression.append(c)
            
        return progression
    
    def save_midi(self, stream_obj, filename='generated_music.mid'):
        """Save the generated music to a MIDI file"""
        stream_obj.write('midi', fp=filename)
        print(f"Music saved to {filename}")

# Example usage
if __name__ == "__main__":
    generator = MusicGenerator()
    
    # Generate a melody
    melody = generator.generate_melody(num_notes=30)
    
    # Save to MIDI file
    generator.save_midi(melody, 'generated_melody.mid')
    
    # Generate a chord progression
    chords = generator.generate_chord_progression(num_chords=10)
    
    # Save to MIDI file
    generator.save_midi(chords, 'generated_chords.mid')
    
    print("Music generation complete!")