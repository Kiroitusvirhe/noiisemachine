import numpy as np
import random

class DrumOscillator:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
        self.phase = 0.0
        
        # Individual volume controls (0-100)
        self.kick_volume = 80   # Kick volume
        self.clap_volume = 50   # Clap volume
    
    def set_kick_volume(self, volume):
        """Set kick volume from 0 to 100"""
        self.kick_volume = max(0, min(100, volume))
    
    def set_clap_volume(self, volume):
        """Set clap volume from 0 to 100"""
        self.clap_volume = max(0, min(100, volume))
    
    def _apply_kick_volume(self, sample):
        """Convert 0-100 kick volume to amplitude multiplier"""
        amplitude = self.kick_volume / 100.0
        return sample * amplitude
    
    def _apply_clap_volume(self, sample):
        """Convert 0-100 clap volume to amplitude multiplier"""
        amplitude = self.clap_volume / 100.0
        return sample * amplitude
    
    def generate_kick(self, duration):
        """Generate a kick drum sound"""
        num_samples = int(self.sample_rate * duration)
        samples = np.zeros(num_samples, dtype=np.float32)
        
        # Kick drum parameters
        start_freq = 150
        end_freq = 50
        decay_time = 0.1
        
        freq_diff = end_freq - start_freq
        samples_per_decay = int(decay_time * self.sample_rate)
        
        for i in range(num_samples):
            if i < samples_per_decay:
                progress = i / samples_per_decay
                current_freq = start_freq + (freq_diff * progress)
            else:
                current_freq = end_freq
            
            phase_inc = (2 * np.pi * current_freq) / self.sample_rate
            raw_sample = np.sin(self.phase)
            
            # Apply volume envelope
            envelope = 1.0
            if i < int(0.01 * self.sample_rate):
                envelope = i / (0.01 * self.sample_rate)
            else:
                decay_progress = (i - (0.01 * self.sample_rate)) / (num_samples - (0.01 * self.sample_rate))
                envelope = 1.0 - (decay_progress ** 0.5)
            
            # Apply envelope and KICK volume
            samples[i] = raw_sample * envelope
            samples[i] = self._apply_kick_volume(samples[i])  # ← Individual kick volume
            
            self.phase += phase_inc
            if self.phase >= 2 * np.pi:
                self.phase -= 2 * np.pi
                
        return samples
    
    def generate_clap(self, duration):
        """Generate a clap with curved decay but sharp overall envelope"""
        num_samples = int(self.sample_rate * duration)
        samples = np.zeros(num_samples, dtype=np.float32)
        
        attack_samples = int(0.001 * self.sample_rate)  # 1ms attack
        
        for i in range(num_samples):
            # White noise - use the original that worked
            raw_sample = random.uniform(-1.0, 1.0)
            
            # Ensure we don't go negative in calculations
            if i < attack_samples:
                envelope = i / attack_samples
            else:
                # Make sure decay_progress is always between 0 and 1
                decay_samples = num_samples - attack_samples
                if decay_samples > 0:  # Avoid division by zero
                    decay_progress = (i - attack_samples) / decay_samples
                    envelope = 1.0 - (decay_progress ** 0.3)
                else:
                    envelope = 0.0
            
            samples[i] = raw_sample * envelope * 0.6
            samples[i] = self._apply_clap_volume(samples[i])
        
        # Very light filtering
        for i in range(1, num_samples):
            samples[i] = 0.9 * samples[i] + 0.1 * samples[i-1]
                
        return samples