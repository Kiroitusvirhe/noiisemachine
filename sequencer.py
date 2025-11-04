import random
import numpy as np

class Sequencer:
    def __init__(self, tempo=120):
        self.tempo = tempo
        self.playing = False
        
        # Randomness parameters
        self.min_freq = 100
        self.max_freq = 1000
        
        # Musical note lengths (in beats) - 32nd, 16th, 8th, quarter
        self.possible_durations = [0.125, 0.25, 0.5, 1.0]
        
        # Random glide parameters
        self.glide_chance = 0.3
        self.min_glide_duration = 0.05
        self.max_glide_duration = 0.3
        
        # Sequence state
        self.current_freq = 440.0
        self.target_freq = 440.0
        self.samples_until_change = 0
        self.samples_until_glide_end = 0
        self.glide_samples_total = 0
        self.glide_step = 0.0
        
    def get_next_event(self, sample_rate, num_samples):
        """Get the frequency for the next chunk of samples"""
        events = []
        
        for i in range(num_samples):
            if self.samples_until_change <= 0:
                self._generate_next_note(sample_rate)
            
            # Apply glide if active
            if self.samples_until_glide_end > 0:
                self.current_freq += self.glide_step
                self.samples_until_glide_end -= 1
                if self.samples_until_glide_end <= 0:
                    self.current_freq = self.target_freq
            
            events.append(self.current_freq)
            self.samples_until_change -= 1
        
        return events
    
    def _generate_next_note(self, sample_rate):
        """Generate the next random note with proper musical timing"""
        start_freq = self.current_freq
        self.target_freq = random.uniform(self.min_freq, self.max_freq)
        
        # Pick a random musical note length
        duration_beats = random.choice(self.possible_durations)
        
        # Convert beats to seconds based on tempo
        duration_seconds = (duration_beats * 60.0) / self.tempo
        
        # Convert to samples
        self.samples_until_change = int(duration_seconds * sample_rate)
        
        # Random glide
        will_glide = random.random() < self.glide_chance
        
        if will_glide:
            glide_seconds = random.uniform(self.min_glide_duration, self.max_glide_duration)
            self.glide_samples_total = int(glide_seconds * sample_rate)
            self.samples_until_glide_end = self.glide_samples_total
            freq_difference = self.target_freq - start_freq
            self.glide_step = freq_difference / self.glide_samples_total if self.glide_samples_total > 0 else 0
            
            # Don't let glide exceed note duration
            max_glide_samples = int(self.samples_until_change * 0.8)
            if self.glide_samples_total > max_glide_samples:
                self.glide_samples_total = max_glide_samples
                self.samples_until_glide_end = max_glide_samples
                self.glide_step = freq_difference / max_glide_samples
        else:
            self.current_freq = self.target_freq
            self.samples_until_glide_end = 0
    
    def set_tempo(self, bpm):
        """Change tempo - this will affect all future note lengths"""
        self.tempo = bpm
    
    def set_frequency_range(self, min_freq, max_freq):
        self.min_freq = min_freq
        self.max_freq = max_freq
    
    def set_glide_chance(self, chance):
        self.glide_chance = max(0.0, min(1.0, chance))
    
    def set_glide_duration_range(self, min_seconds, max_seconds):
        self.min_glide_duration = min_seconds
        self.max_glide_duration = max_seconds