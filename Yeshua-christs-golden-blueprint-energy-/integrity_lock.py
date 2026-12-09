# ====================================================================
# PROJECT NAME : Yeshua Christ's Golden Blueprint Master Engine
# MODULE       : integrity_lock.py
# RELEASE      : Absolute, Final, and Immutable Open-Source Build
# ENVIRONMENT  : Pydroid 3 Pure Python Safe Execution Environment
# NOTICE       : THIS IS A SOFTWARE INTEGRITY MONITOR ONLY. 
#                IT VERIFS DATA RECTITUDE IN SIMULATED TEXT REGISTERS.
#                IT DOES NOT INTERFACE WITH REAL PHYSICAL POWER HARDWARE.
# ====================================================================

import hashlib
import os
import time
import sys

def calculate_file_sha256(file_path):
    """Calculates the SHA-256 hash string of a target file block."""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def run_integrity_watchdog_loop():
    workspace_dir = "./master_workspace"
    target_files = {
        "spatial_vector_map.json": None,
        "system_production_config.json": None
    }
    
    print("=" * 72)
    print("  YESHUA CHRIST'S GOLDEN BLUEPRINT: WATCHDOG INTEGRITY ENGAGED   ")
    print("=" * 72)
    print(" !! SAFETY NOTICE: THIS MONITOR CHECKS SIMULATED MATH REGISTER FILES. !!")
    print(" !! IT DOES NOT CONFIGURE OR SAFEGUARD ACTUAL PHYSICAL HIGH-VOLTAGE NODES. !!")
    print("-" * 72)
    
    # Verify workspace container exists
    if not os.path.exists(workspace_dir):
        print(f"[WARN] Target directory '{workspace_dir}' not detected.")
        print(" -> Execute 'master_blueprint_engine.py' first to synthesize simulation variables.")
        sys.exit(1)
        
    print("[INITIALIZING] Capturing primary baseline hashes...")
    for filename in target_files.keys():
        path = os.path.join(workspace_dir, filename)
        initial_hash = calculate_file_sha256(path)
        if initial_hash:
            target_files[filename] = initial_hash
            print(f" -> {filename} Baseline Captured: {initial_hash[:16]}...")
        else:
            print(f"[ERROR] Required ledger file missing at runtime: {path}")
            sys.exit(1)
            
    print("\n[MONITOR ACTIVE] Continuous scan running (5-second structural pass interval).")
    print("                 Press Ctrl+C to terminate the local check environment.\n")
    
    try:
        while True:
            time.sleep(5)
            for filename, baseline_hash in target_files.items():
                path = os.path.join(workspace_dir, filename)
                current_hash = calculate_file_sha256(path)
                
                if current_hash is None:
                    print(f"\n[ALERT - MUTATION DETECTED] File REMOVED or BLOCKED: {filename}")
                    print(" -> Halting local validation tracking to preserve registry truth.")
                    sys.exit(1)
                elif current_hash != baseline_hash:
                    print(f"\n[ALERT - MUTATION DETECTED] Unauthorized hash shift on {filename}!")
                    print(f"    Expected: {baseline_hash}")
                    print(f"    Detected: {current_hash}")
                    sys.exit(1)
                    
    except KeyboardInterrupt:
        print("\n[TERMINATED] Integrity watchdog closed by system operator request cleanly.")
        print("=" * 72)

if __name__ == '__main__':
    run_integrity_watchdog_loop()
