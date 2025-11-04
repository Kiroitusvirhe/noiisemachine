import numpy as np

class BassOscillator:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
        self.phase = 0.0
        self.volume = 80
    
    def set_volume(self, volume):
        self.volume = max(0, min(100, volume))
    
    def generate_samples(self, num_samples, frequency):
        """Generate samples at given frequency with continuous phase"""
        samples = np.zeros(num_samples, dtype=np.float32)
        
        phase_inc = (2 * np.pi * frequency) / self.sample_rate
        
        for i in range(num_samples):
            samples[i] = np.sin(self.phase) * (self.volume / 100.0) * 0.8
            self.phase += phase_inc
            if self.phase >= 2 * np.pi:
                self.phase -= 2 * np.pi
                
        return samples