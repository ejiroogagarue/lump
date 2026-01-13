"""
================================================================================
BOX CARRIER - MILESTONE 0: BOOT TEST
================================================================================

Repository: https://github.com/ejiroogagarue/ogagaa

GOAL: PyBullet runs, you can see one object.
BUILD: Plane + one box
ACTION: Drop box, let it settle

PASS CRITERIA:
  ✓ Box falls and settles
  ✓ No glitches or physics explosions
  ✓ Simulation runs smoothly

OUTPUT:
  - outputs/milestone_0/output.mp4 (5s video - record manually)
  - outputs/milestone_0/metrics.csv

WHAT THIS PROVES:
  - PyBullet works on your machine
  - Basic physics is functioning
  - You can record videos and metrics

================================================================================
"""

import pybullet as p
import pybullet_data
import time
import os
import csv

# ============================================================================
# CONFIGURATION (Constants - all in one place)
# ============================================================================
BOX_SIZE = [0.4, 0.3, 0.3]        # 40cm x 30cm x 30cm (length x width x height)
BOX_START_HEIGHT = 1.0            # Drop from 1 meter
BOX_MASS = 10.0                   # 10 kg
SIMULATION_SECONDS = 5            # Run for 5 seconds
TIME_STEP = 1.0 / 240.0           # Physics at 240 Hz (smooth simulation)
GRAVITY = -9.81                   # Earth gravity (m/s²)

# Output paths
OUTPUT_DIR = "outputs/milestone_0"
METRICS_FILE = os.path.join(OUTPUT_DIR, "metrics.csv")


# ============================================================================
# SETUP FUNCTIONS (Create environment)
# ============================================================================

def initialize_physics():
    """
    Connect to PyBullet and configure physics settings.
    
    Returns:
        int: Physics client ID (not really used, but good practice)
    """
    physics_client = p.connect(p.GUI)  # GUI mode = visual window
    p.setAdditionalSearchPath(pybullet_data.getDataPath())  # Find built-in models
    p.setGravity(0, 0, GRAVITY)  # Gravity pulls down (negative Z)
    p.setTimeStep(TIME_STEP)     # Physics runs at 240 Hz
    print("  ✓ Physics engine connected")
    return physics_client


def load_ground_plane():
    """
    Load the ground plane (floor).
    
    Returns:
        int: Plane body ID (not really needed, but good practice)
    """
    plane_id = p.loadURDF("plane.urdf")  # Built-in plane model
    print("  ✓ Ground plane loaded")
    return plane_id


def create_box():
    """
    Create a single box at the starting height.
    
    HOW IT WORKS:
        1. Calculate half-extents (PyBullet uses HALF sizes)
        2. Create collision shape (invisible, for physics)
        3. Create visual shape (visible, with color)
        4. Combine into multibody (the actual object)
    
    Returns:
        int: Box body ID (used to track the box)
    """
    # Calculate half-extents (PyBullet uses HALF sizes, not full sizes)
    box_half = [s/2 for s in BOX_SIZE]
    
    # Create collision shape (invisible, used for physics calculations)
    col_shape = p.createCollisionShape(p.GEOM_BOX, halfExtents=box_half)
    
    # Create visual shape (visible, cardboard brown color)
    vis_shape = p.createVisualShape(
        p.GEOM_BOX, 
        halfExtents=box_half, 
        rgbaColor=[0.76, 0.60, 0.42, 1.0]  # Cardboard brown [R, G, B, Alpha]
    )
    
    # Combine into a multibody (the actual object in the simulation)
    box_id = p.createMultiBody(
        baseMass=BOX_MASS,                      # 10 kg box
        baseCollisionShapeIndex=col_shape,      # Physics shape
        baseVisualShapeIndex=vis_shape,         # Visual shape
        basePosition=[0, 0, BOX_START_HEIGHT]   # Start at 1 meter height
    )
    
    print(f"  ✓ Box created at {BOX_START_HEIGHT}m height")
    print(f"    Size: {BOX_SIZE[0]}m x {BOX_SIZE[1]}m x {BOX_SIZE[2]}m")
    print(f"    Mass: {BOX_MASS} kg")
    
    return box_id


def setup_camera():
    """
    Position the camera to view the simulation nicely.
    
    This sets where the "virtual camera" is positioned to look at the scene.
    """
    p.resetDebugVisualizerCamera(
        cameraDistance=2,              # 2 meters away from target
        cameraYaw=45,                  # Rotate 45 degrees horizontally
        cameraPitch=-30,               # Look down 30 degrees
        cameraTargetPosition=[0, 0, 0.5]  # Look at center, slightly above floor
    )


# ============================================================================
# SIMULATION FUNCTIONS (Run the physics)
# ============================================================================

def run_simulation(box_id, duration_seconds):
    """
    Run the physics simulation and track metrics.
    
    WHAT IT DOES:
        1. Calculate number of physics steps needed
        2. Loop through steps, stepping physics forward
        3. Track box position, velocity, and glitches
        4. Print progress every second
        5. Return all metrics as a dictionary
    
    Args:
        box_id: The box to track (from create_box())
        duration_seconds: How long to run the simulation
    
    Returns:
        dict: Metrics including start_pos, final_pos, max_velocity, glitches, settled, etc.
    """
    # Calculate number of physics steps
    steps = int(duration_seconds / TIME_STEP)
    
    # Track initial state
    start_pos, _ = p.getBasePositionAndOrientation(box_id)
    min_z = start_pos[2]
    max_velocity = 0.0
    glitches = 0
    
    print(f"\nRunning {duration_seconds}s simulation ({steps} steps)...")
    print("  Time  | Box Z    | Velocity")
    print("  " + "-" * 33)
    
    # Main simulation loop
    for i in range(steps):
        # Step physics forward one timestep
        p.stepSimulation()
        
        # Get current box state
        pos, _ = p.getBasePositionAndOrientation(box_id)
        linear_velocity, _ = p.getBaseVelocity(box_id)
        
        # Calculate velocity magnitude (speed)
        velocity_magnitude = (
            linear_velocity[0]**2 + 
            linear_velocity[1]**2 + 
            linear_velocity[2]**2
        )**0.5
        
        # Track metrics
        min_z = min(min_z, pos[2])  # Lowest point reached
        max_velocity = max(max_velocity, velocity_magnitude)  # Fastest speed
        
        # Check for glitches (box falling through floor or going to infinity)
        if pos[2] < -1.0 or abs(pos[0]) > 100 or abs(pos[1]) > 100:
            glitches += 1
        
        # Print progress every second (240 steps = 1 second at 240 Hz)
        if i % 240 == 0:
            t = i / 240.0
            print(f"  {t:4.1f}s | {pos[2]:6.3f}m | {velocity_magnitude:6.2f}m/s")
        
        # Slow down to real-time (approximately)
        time.sleep(TIME_STEP)
    
    # Get final state
    final_pos, _ = p.getBasePositionAndOrientation(box_id)
    final_velocity, _ = p.getBaseVelocity(box_id)
    final_velocity_magnitude = (
        final_velocity[0]**2 + 
        final_velocity[1]**2 + 
        final_velocity[2]**2
    )**0.5
    
    # Box is "settled" if velocity is very low (< 1 cm/s)
    settled = final_velocity_magnitude < 0.01
    
    # Expected final height: half box height (box resting on floor)
    expected_final_height = BOX_SIZE[2] / 2
    
    # Package all metrics into a dictionary
    metrics = {
        'start_pos': start_pos,
        'final_pos': final_pos,
        'expected_final_height': expected_final_height,
        'max_velocity': max_velocity,
        'final_velocity': final_velocity_magnitude,
        'glitches': glitches,
        'settled': settled,
        'height_error': abs(final_pos[2] - expected_final_height)
    }
    
    return metrics


# ============================================================================
# METRICS FUNCTIONS (Save and analyze data)
# ============================================================================

def save_metrics(metrics):
    """
    Save metrics to CSV file.
    
    Args:
        metrics: Dictionary of metrics from run_simulation()
    """
    # Create output directory if it doesn't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Write CSV file
    with open(METRICS_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        
        # Header row
        writer.writerow(['metric', 'value', 'unit'])
        
        # Data rows
        writer.writerow(['simulation_duration', SIMULATION_SECONDS, 'seconds'])
        writer.writerow(['box_start_height', metrics['start_pos'][2], 'meters'])
        writer.writerow(['box_final_height', metrics['final_pos'][2], 'meters'])
        writer.writerow(['expected_final_height', metrics['expected_final_height'], 'meters'])
        writer.writerow(['height_error', metrics['height_error'], 'meters'])
        writer.writerow(['final_velocity', metrics['final_velocity'], 'm/s'])
        writer.writerow(['max_velocity', metrics['max_velocity'], 'm/s'])
        writer.writerow(['settled', 'yes' if metrics['settled'] else 'no', 'boolean'])
        writer.writerow(['glitches', metrics['glitches'], 'count'])
    
    print(f"  ✓ Metrics saved to {METRICS_FILE}")


def print_results(metrics):
    """
    Print simulation results in a readable format.
    
    Args:
        metrics: Dictionary of metrics from run_simulation()
    """
    print(f"\n{'='*70}")
    print("SIMULATION RESULTS")
    print(f"{'='*70}")
    print(f"Start height:     {metrics['start_pos'][2]:.3f}m")
    print(f"Final height:     {metrics['final_pos'][2]:.3f}m")
    print(f"Expected height:  {metrics['expected_final_height']:.3f}m")
    print(f"Height error:     {metrics['height_error']*100:.1f}cm")
    print(f"Final velocity:   {metrics['final_velocity']:.4f}m/s")
    print(f"Max velocity:     {metrics['max_velocity']:.2f}m/s")
    print(f"Settled:          {'YES ✓' if metrics['settled'] else 'NO ✗'}")
    print(f"Glitches:         {metrics['glitches']} {'✗' if metrics['glitches'] > 0 else '✓'}")


def check_pass_criteria(metrics):
    """
    Check if milestone passes all criteria.
    
    PASS CRITERIA:
        1. Box settled (velocity < 0.01 m/s)
        2. No glitches (box didn't fall through floor or explode)
        3. Final height correct (within 2cm of expected)
    
    Args:
        metrics: Dictionary of metrics from run_simulation()
    
    Returns:
        bool: True if all criteria pass, False otherwise
    """
    print(f"\n{'='*70}")
    print("PASS CRITERIA CHECK")
    print(f"{'='*70}")
    
    passed = True
    
    # Criterion 1: Box settled
    if metrics['settled']:
        print("  ✓ Box settled (velocity < 0.01 m/s)")
    else:
        print("  ✗ Box did NOT settle (still moving)")
        passed = False
    
    # Criterion 2: No glitches
    if metrics['glitches'] == 0:
        print("  ✓ No glitches detected")
    else:
        print(f"  ✗ {metrics['glitches']} glitches detected!")
        passed = False
    
    # Criterion 3: Final height correct (within 2cm)
    if metrics['height_error'] < 0.02:
        print(f"  ✓ Final height correct (error: {metrics['height_error']*100:.1f}cm)")
    else:
        print(f"  ✗ Final height incorrect (error: {metrics['height_error']*100:.1f}cm)")
        passed = False
    
    return passed


# ============================================================================
# MAIN FUNCTION (Orchestrates everything)
# ============================================================================

def main():
    """
    Main function - orchestrates the entire milestone.
    
    FLOW:
        1. SETUP: Initialize physics, load plane, create box, set camera
        2. RUN: Execute simulation loop
        3. ANALYZE: Print results, save metrics, check pass criteria
    
    This is the "high-level" view. All the details are in the helper functions above.
    """
    print("=" * 70)
    print("MILESTONE 0: BOOT TEST")
    print("=" * 70)
    print("Goal: Box falls and settles. No glitches.")
    print("=" * 70)
    
    # -------------------------------------------------------------------------
    # STEP 1: SETUP (Create environment)
    # -------------------------------------------------------------------------
    print("\n[1/3] SETUP")
    print("-" * 70)
    
    initialize_physics()
    load_ground_plane()
    box_id = create_box()
    setup_camera()
    
    # -------------------------------------------------------------------------
    # STEP 2: RUN SIMULATION
    # -------------------------------------------------------------------------
    print("\n[2/3] RUNNING SIMULATION")
    print("-" * 70)
    
    metrics = run_simulation(box_id, SIMULATION_SECONDS)
    
    # -------------------------------------------------------------------------
    # STEP 3: ANALYZE RESULTS
    # -------------------------------------------------------------------------
    print("\n[3/3] ANALYZING RESULTS")
    print("-" * 70)
    
    print_results(metrics)
    save_metrics(metrics)
    passed = check_pass_criteria(metrics)
    
    # -------------------------------------------------------------------------
    # FINAL MESSAGE
    # -------------------------------------------------------------------------
    print(f"\n{'='*70}")
    if passed:
        print("🎉 MILESTONE 0 PASSED!")
        print("\nNext steps:")
        print("  1. Record a 5-second video (QuickTime Screen Recording)")
        print("  2. Save it to: outputs/milestone_0/output.mp4")
        print("  3. Review metrics.csv")
        print("  4. Move to Milestone 1!")
    else:
        print("❌ MILESTONE 0 FAILED")
        print("\nTroubleshooting:")
        print("  - Check if PyBullet is installed correctly")
        print("  - Try adjusting TIME_STEP or SIMULATION_SECONDS")
        print("  - Review error messages above")
    print(f"{'='*70}\n")
    
    # Keep window open so user can see final state
    print("Press Enter to close simulation window...")
    input()
    
    p.disconnect()
    print("\n✓ Simulation ended.")


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    main()
