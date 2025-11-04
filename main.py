from audio_engine import AudioEngine
from ui import SynthUI
import msvcrt

def main():
    print("=== DRUM MACHINE ===")
    print("1: Play/Pause")
    print("2: Toggle Drums Mute")
    print("ESC: Quit")
    print("\nReady...")
    
    # Create engine and UI
    audio_engine = AudioEngine(tempo=120)
    ui = SynthUI(audio_engine)
    
    # Set initial volumes
    audio_engine.set_kick_volume(90)
    audio_engine.set_clap_volume(70)
    
    # Main loop
    running = True
    while running:
        ui.show_status()
        
        if msvcrt.kbhit():
            key = msvcrt.getch()
            running = ui.handle_input(key)

if __name__ == "__main__":
    main()