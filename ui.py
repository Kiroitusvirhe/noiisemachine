class SynthUI:
    def __init__(self, audio_engine):
        self.audio_engine = audio_engine
        
    def show_status(self):
        """Show current status"""
        drums_status = "MUTED" if self.audio_engine.drums_muted else "ON"
        play_status = "PLAYING" if self.audio_engine.playing else "PAUSED "
        
        status_line = f"\rStatus: {play_status} | Drums: {drums_status} | 1=Play/Pause 2=Mute Drums ESC=Quit"
        print(status_line, end="", flush=True)
    
    def handle_input(self, key):
        """Handle user input and return True if should continue, False if quit"""
        if key == b'1':
            if self.audio_engine.playing:
                self.audio_engine.stop_stream()
            else:
                self.audio_engine.start_stream()
            return True
            
        elif key == b'2':
            # Toggle drums mute
            self.audio_engine.toggle_drums_mute()
            print(f"\nDrums {'muted' if self.audio_engine.drums_muted else 'unmuted'}")
            return True
                
        elif key == b'\x1b':  # ESC
            self.audio_engine.stop_stream()
            print("\n\nShutting down...")
            return False
        
        else:
            return True