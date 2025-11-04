import numpy as np

class Oscillator:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
        self.frequency = 440.0
        self.phase = 0.0
        self.wave_type = "sine"
        
    def generate_chunk(self, num_samples, frequency):
        """Generate a chunk of audio samples at the given frequency"""
        samples = np.zeros(num_samples, dtype=np.float32)
        phase_inc = (2 * np.pi * frequency) / self.sample_rate
        
        for i in range(num_samples):
            if self.wave_type == "sine":
                samples[i] = 0.3 * np.sin(self.phase)
            
            self.phase += phase_inc
            if self.phase >= 2 * np.pi:
                self.phase -= 2 * np.pi
                
        return samples
    
    def set_frequency(self, freq):
        """Set the current frequency"""
        self.frequency = freq