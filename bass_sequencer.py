class BassSequencer:
    def __init__(self, tempo=120):
        self.tempo = tempo
        self.playing = False
        
        self.a1_freq = 55.00
        self.pattern = [50, 50, 50, 80, 50, 50, 50, 50]
        
        self.current_step = 0
        self.samples_until_change = 0
        self.current_volume = 80
        
        # Make notes 80% of 8th note duration, 20% gap
        self.note_length_ratio = 0.8
        
        # Crossfade between notes
        self.crossfade_samples = 5  # Very short crossfade
    
    def get_next_events(self, sample_rate, num_samples):
        """Return (frequency, volume, envelope) with smooth transitions"""
        frequencies = []
        volumes = []
        envelopes = []  # Now returns envelope value (0.0-1.0) instead of boolean
        
        # Calculate durations
        beat_duration_seconds = 60.0 / self.tempo
        eighth_note_duration_seconds = beat_duration_seconds / 2
        note_duration_samples = int(eighth_note_duration_seconds * self.note_length_ratio * sample_rate)
        rest_duration_samples = int(eighth_note_duration_seconds * (1 - self.note_length_ratio) * sample_rate)
        total_step_samples = note_duration_samples + rest_duration_samples
        
        for i in range(num_samples):
            # Time for next note?
            if self.samples_until_change <= 0:
                self.current_volume = self.pattern[self.current_step]
                self.current_step = (self.current_step + 1) % len(self.pattern)
                self.samples_until_change = total_step_samples
                self.time_in_step = 0
            
            # Calculate envelope with crossfade
            time_in_step = total_step_samples - self.samples_until_change
            
            if time_in_step < self.crossfade_samples:
                # Note start - fade in
                envelope = time_in_step / self.crossfade_samples
            elif time_in_step < note_duration_samples - self.crossfade_samples:
                # Note sustain - full volume
                envelope = 1.0
            elif time_in_step < note_duration_samples:
                # Note end - fade out
                fade_out_progress = (time_in_step - (note_duration_samples - self.crossfade_samples)) / self.crossfade_samples
                envelope = 1.0 - fade_out_progress
            else:
                # Rest period - silence
                envelope = 0.0
            
            frequencies.append(self.a1_freq)
            volumes.append(self.current_volume)
            envelopes.append(envelope)
            
            self.samples_until_change -= 1
            self.time_in_step += 1
        
        return frequencies, volumes, envelopes
    
    def set_tempo(self, bpm):
        self.tempo = bpm