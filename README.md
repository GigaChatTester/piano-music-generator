# Piano Music Generator

Welcome to the Piano Music Generator! This project uses Python to algorithmically create piano music, providing unique compositions using various classes and patterns.

## Introduction

This project introduces a new algorithm for generating piano music using Python. It aims to explore different musical patterns and scales to create harmonious and engaging piano pieces. Perfect for music enthusiasts, developers, and researchers interested in algorithmic music composition.

## Features

- **MinorMusicGenerator Class**: Contains pre-defined notes and chords calculated for a given scale. It ensures that notes sound harmonious when played together.
- **GeneratorXX.py**: Provides several example generators that utilize various tempos, baselines, and patterns.

## Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone https://github.com/GigaChatTester/piano-music-generator.git
   cd piano-music-generator
   ```

2. **Install Dependencies**
   Make sure to have Python installed. Install any necessary packages via pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Generators**
   You can run the example generators using:
   ```bash
   python Generator01.py
   ```

## Usage Examples

Here's how you can utilize the generators to create your own music:

- **Generate Music with Various Tempos:**
  ```python
  from minor_generator import MinorMusicGenerator
  
  generator = MinorMusicGenerator()
  music = generator.generate_tempo_based_music(tempo=120)
  print(music)
  ```

- **Explore Different Chord Patterns:**
  ```python
  generator = MinorMusicGenerator()
  chords = generator.explore_chord_patterns(scale='C minor')
  ```

## Examples

Check out some of the generated music examples:

- **Generator 01**: [Example 01 on GitHub](https://github.com/Skripkon/music-generator/assets/78466953/55daab4c-9a9a-406e-971a-473a8c61ca15)
- **Generator 02**: [Example 02 on GitHub](https://github.com/Skripkon/piano-music-generator/assets/78466953/ce84c8d8-2822-4094-a984-21547ac8a0b0)

## Contributing

We welcome contributions! Please fork the repository and create a pull request with your enhancements.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
