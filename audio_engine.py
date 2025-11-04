import sounddevice as sd
import numpy as np
from drum_oscillator import DrumOscillator
from drum_sequencer import DrumSequencer

class AudioEngine:
    def __init__(self, tempo=120):
        self.playing = False
        self.stream = None
        self.sample_rate = 44100
        
        # Create drum modules only
        self.drum_oscillator = DrumOscillator(self.sample_rate)
        self.drum_sequencer = DrumSequencer(tempo)
        
        # Drum buffers
        self.current_kick_samples = None
        self.kick_buffer_pos = 0
        self.current_clap_samples = None
        self.clap_buffer_pos = 0
        
        # Mute states
        self.drums_muted = False
    
    def start_stream(self):
        if self.stream is None:
            self.stream = sd.OutputStream(
                samplerate=self.sample_rate,
                channels=1,
                dtype=np.float32,
                callback=self.audio_callback,
                blocksize=256
            )
        self.stream.start()
        self.playing = True
        self.drum_sequencer.playing = True
    
    def stop_stream(self):
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None
        self.playing = False
        self.drum_sequencer.playing = False
    
    def audio_callback(self, outdata, frames, time_info, status):
        # Generate drum sounds (if not muted)
        drum_samples = np.zeros(frames, dtype=np.float32)
        if not self.drums_muted:
            kick_triggers, clap_triggers = self.drum_sequencer.get_next_events(self.sample_rate, frames)
            
            for i in range(frames):
                # Handle kick triggers
                if kick_triggers[i] == 'kick':
                    self.current_kick_samples = self.drum_oscillator.generate_kick(0.2)
                    self.kick_buffer_pos = 0
                
                # Handle clap triggers  
                if clap_triggers[i] == 'clap':
                    self.current_clap_samples = self.drum_oscillator.generate_clap(0.1)
                    self.clap_buffer_pos = 0
                
                # Mix current drum sounds if playing
                kick_sample = 0.0
                clap_sample = 0.0
                
                if self.current_kick_samples is not None and self.kick_buffer_pos < len(self.current_kick_samples):
                    kick_sample = self.current_kick_samples[self.kick_buffer_pos]
                    self.kick_buffer_pos += 1
                else:
                    self.current_kick_samples = None
                    
                if self.current_clap_samples is not None and self.clap_buffer_pos < len(self.current_clap_samples):
                    clap_sample = self.current_clap_samples[self.clap_buffer_pos]
                    self.clap_buffer_pos += 1
                else:
                    self.current_clap_samples = None
                
                drum_samples[i] = kick_sample + clap_sample
        
        outdata[:, 0] = drum_samples
    
    def set_tempo(self, bpm):
        self.drum_sequencer.set_tempo(bpm)
    
    def set_kick_volume(self, volume):
        self.drum_oscillator.set_kick_volume(volume)
    
    def set_clap_volume(self, volume):
        self.drum_oscillator.set_clap_volume(volume)
    
    def toggle_drums_mute(self):
        """Toggle drums mute on/off"""
        self.drums_muted = not self.drums_muted
        return self.drums_muted