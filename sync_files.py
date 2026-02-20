import time
import shutil
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- CONFIGURATION ---
SOURCE_DIR = r"\\4dsubmittal\Temp\transfer"
DESTINATIONS = [
    r"C:\Users\Sam\git\pdf-builder-demo\assets",
    r"C:\Users\Sam\git\pdf-annotator-demo\public"
]


class SyncHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            self.copy_file(event.src_path)

    def on_created(self, event):
        if not event.is_directory:
            self.copy_file(event.src_path)

    def copy_file(self, src_path):
        filename = os.path.basename(src_path)
        print(f"Detected change: {filename}")

        for dest_folder in DESTINATIONS:
            try:
                dest_path = os.path.join(dest_folder, filename)
                shutil.copy2(src_path, dest_path)
                print(f"  -> Copied to: {dest_folder}")
            except Exception as e:
                print(f"  !! Error copying to {dest_folder}: {e}")


if __name__ == "__main__":
    event_handler = SyncHandler()
    observer = Observer()
    observer.schedule(event_handler, SOURCE_DIR, recursive=False)

    print(f"Monitoring {SOURCE_DIR}...")
    print("Press Ctrl+C to stop.")

    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
