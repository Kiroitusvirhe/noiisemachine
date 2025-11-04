class DrumSequencer:
    def __init__(self, tempo=120):
        self.tempo = tempo
        self.playing = False
        
        # Patterns - 1 = play, 0 = rest
        self.kick_pattern = [1, 1, 1, 1]    # Every quarter note
        self.clap_pattern = [0, 1, 0, 1]    # On beats 2 and 4
        
        self.current_step = 0
        self.samples_until_next_beat = 0
        self.beat_duration_samples = 0
        
    def get_next_events(self, sample_rate, num_samples):
        """Return drum triggers for the next chunk of samples"""
        kick_events = []
        clap_events = []
        
        # Calculate quarter note duration in samples
        beat_duration_seconds = 60.0 / self.tempo
        self.beat_duration_samples = int(beat_duration_seconds * sample_rate)
        
        for i in range(num_samples):
            # Time for next beat?
            if self.samples_until_next_beat <= 0:
                # Check patterns for this step
                kick_trigger = 'kick' if self.kick_pattern[self.current_step] == 1 else None
                clap_trigger = 'clap' if self.clap_pattern[self.current_step] == 1 else None
                
                kick_events.append(kick_trigger)
                clap_events.append(clap_trigger)
                
                # Move to next step in pattern
                self.current_step = (self.current_step + 1) % len(self.kick_pattern)
                self.samples_until_next_beat = self.beat_duration_samples
            else:
                kick_events.append(None)
                clap_events.append(None)
                self.samples_until_next_beat -= 1
        
        return kick_events, clap_events
    
    def set_tempo(self, bpm):
        self.tempo = bpm