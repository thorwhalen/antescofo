# antescofo.simple_antescofo_score_generator

Utility script to generate a simple Antescofo score file for the demo.

The score defines two notes and three actions:

1. When NOTE_1 is detected (or time passes), send an OSC message to PD synth.
2. When NOTE_2 is detected, change the global tempo variable.
3. The PD patch will be listening for ‘/synth/play’ and react accordingly.

### Functions

| [`generate_score`](#antescofo.simple_antescofo_score_generator.generate_score)()   | Generates a simple, playable Antescofo score.   |
|---------------------------------------------------------------------|-------------------------------------------------|

### antescofo.simple_antescofo_score_generator.generate_score()

Generates a simple, playable Antescofo score.
