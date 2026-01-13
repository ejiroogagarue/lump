# Box Carrier: Incremental Execution Plan

**Repository:** https://github.com/ejiroogagarue/ogagaa

---

## The Rule

**You do NOT start the next milestone until the current one produces:**
- `output.mp4` (10 to 30 seconds)
- `metrics.csv` (even if it's 5 rows)
- One sentence: "What changed, what improved"

---

## The Goal

Build a physics-based simulation that proves a robot arm can extract boxes from a tightly packed ("sardine-style") container and stack them onto a pallet without causing the pile to collapse.

**Scope:**
- Single SKU (one box type)
- Messy stacking
- Gradually scale from 1 box → 50 boxes

**Tooling:**
- Python
- PyBullet
- NumPy

---

## The Core Problem: "The Sardine Constraint"

Unlike standard pick-and-place (which picks isolated objects from a bin), lumping involves **interdependent physics**:

- Boxes support each other
- Removing one box changes the friction and balance of its neighbors
- **Failure Mode:** "Avalanche" — pulling one box causes the wall to collapse

---

## Milestone Roadmap

Build these in order. **Do not skip ahead.**

---

### Milestone 0: Boot Test

**Goal:** PyBullet runs, you can see one object.

**Build:**
- Plane + one box

**Action:**
- Drop box, let it settle

**Pass Criteria:**
- Box falls and settles
- No glitches or physics explosions
- Simulation runs smoothly

**Output:**
- `outputs/milestone_0/output.mp4` (5s video)
- `outputs/milestone_0/metrics.csv` with: simulation_duration, box_start_height, box_final_height, settled, glitches

**What This Proves:**
- PyBullet works on your machine
- Basic physics is functioning
- You can record videos

---

### Milestone 1: Pick and Place with a Cheat

**Goal:** Move 1 box from A to B using "magic glue" (constraint).

**Build:**
- Robot arm (Panda or UR5)
- One box
- Two target positions (A and B)

**Action:**
1. Move to box
2. Attach constraint (magic glue)
3. Move to target B
4. Release constraint
5. Repeat 5 times

**Pass Criteria:**
- 5 successful pick-place cycles in a row
- Arm moves smoothly
- Box reaches target position

**Output:**
- Video of 5 cycles (10-30 seconds)
- CSV with 5 rows: cycle_number, cycle_time, success

**What This Proves:**
- Your code loop works
- Robot can move boxes
- You can record metrics

---

### Milestone 2: Add a Pallet Grid (Still 1 Box at a Time)

**Goal:** Place into a fixed grid slot instead of random target.

**Build:**
- Pallet zone with simple 2x2 grid (4 slots)
- One box

**Action:**
- Place box into slot 1, then slot 2, then slot 3, then slot 4

**Pass Criteria:**
- Fill 4 slots cleanly
- Boxes placed in correct positions

**Output:**
- Video of 4 placements
- CSV: slot_index, placement_error_x, placement_error_y, placement_error_z

**What This Proves:**
- Pattern placement basics work
- Without container complexity yet

---

### Milestone 3: Add a Second Box (Collision Realism Starts)

**Goal:** Pick one box without disturbing the other.

**Build:**
- 2 boxes close together
- Slight random offset between them

**Action:**
- Pick box A, place it
- Pick box B, place it

**Pass Criteria:**
- 2 picks succeed
- No "explosions"
- No box flying away unexpectedly
- Other box doesn't fall over when first is extracted

**Output:**
- Video of 2 picks
- CSV: box_id, success, collisions_count, other_box_fell

**What This Proves:**
- First real physics interaction test
- Can handle multiple objects

---

### Milestone 4: Make a "Wall" (Not a Container Yet)

**Goal:** Simulate tight packing on one face.

**Build:**
- 12 boxes as a 3x4 wall on the floor (touching, dense)
- Boxes placed side-by-side and stacked

**Action:**
- Pick the top corner box first (easiest)
- Extract 3 boxes total

**Pass Criteria:**
- Extract 3 boxes without causing more than 2 boxes to fall
- Pile remains mostly stable

**Output:**
- Video of 3 extractions
- CSV: extraction_number, boxes_fell_count, pile_stable

**What This Proves:**
- "Sardine behavior" without container geometry
- Can extract from a dense wall

---

### Milestone 5: Add 3 Walls (Container Shape, Still Small Count)

**Goal:** Introduce tight space without full complexity.

**Build:**
- Container walls + floor
- Only 12 boxes inside (same wall formation)

**Action:**
- Extract 3 boxes and place to grid

**Pass Criteria:**
- 3 extract and place cycles complete
- No major avalanches

**Output:**
- Video of 3 cycles
- CSV: cycle_number, success, fall_events, cycle_time

**What This Proves:**
- First real "container" milestone
- But with only 12 boxes (manageable)

---

### Milestone 6: Add "Pull Then Glue" (Start Your Wedge)

**Goal:** Friction pull 30% before the constraint attaches.

**Build:**
- Same as Milestone 5 (container + 12 boxes)

**Action:**
1. Push into box
2. Apply backward pull for 0.3 box length
3. Then attach glue (constraint)
4. Then place

**Pass Criteria:**
- 3 successful pulls without avalanche
- Pull distance achieved before glue

**Output:**
- Video of 3 pulls
- CSV: pull_number, pull_distance, falls_count

**What This Proves:**
- Introduces Pull idea without fighting full gripping yet

---

### Milestone 7: Remove Glue for 1 Real Pick

**Goal:** One true grip pick in the container.

**Build:**
- Same 12-box container

**Action:**
- Gripper closes
- Lifts box
- Transports to pallet
- Releases

**Pass Criteria:**
- 1 clean pick and place without slip
- Box doesn't fall from gripper

**Output:**
- Video of 1 pick
- CSV: success, slip_occurred, grip_force, cycle_time

**What This Proves:**
- Real gripping works
- Only one pick — do not chase perfection yet

---

### Milestone 8: Scale Count Gradually

**You scale by doubling only after stability:**

1. **12 boxes → 20 boxes**
   - Pass: 10 successful cycles
   - Avalanche events rare and explainable

2. **20 boxes → 35 boxes**
   - Pass: 10 successful cycles
   - Avalanche events rare and explainable

3. **35 boxes → 50 boxes** (FINAL GOAL)
   - Pass: 10 successful cycles
   - Avalanche events rare and explainable

**Output for Each Scale:**
- Video of 10 cycles
- CSV: cycle_number, success, avalanche, cycle_time, boxes_remaining

**What This Proves:**
- System works at target scale
- Gradual scaling catches issues early

---

## Your Daily Work Loop

**Each day you do exactly:**

1. Run the sim and save a video
2. Change **one thing only**
3. Run again and compare metrics
4. Commit

**Key Principle:**
> **If you can't point to the video difference, the change was not worth it.**

---

## Final Success Metrics

| Metric | Target |
|--------|--------|
| **Extraction Success** | >90% |
| **Pile Stability** (Avalanches) | 0-2 events max |
| **Cycle Time** | <15 seconds |
| **Pallet Drift** | <2cm |

---

## Project Philosophy

- **Brick by Brick:** One milestone at a time, prove it works
- **Trial & Error:** Learn by building, not by reading
- **Video-First:** If you can't see it working, it doesn't work
- **Metrics-Driven:** Track everything, compare runs
- **Simulation-First:** Prove concepts in sim before hardware

---

## File Structure

```
Lump/
├── PROJECT_SPEC.md          # This document
├── LEARNING_LOG.md          # Your experiment notes
├── requirements.txt         # Dependencies
├── milestone_0_boot.py      # Milestone 0 script
├── milestone_1_pick_place.py
├── milestone_2_pallet_grid.py
├── ... (one file per milestone)
├── outputs/
│   ├── milestone_0/
│   │   ├── output.mp4
│   │   └── metrics.csv
│   ├── milestone_1/
│   │   ├── output.mp4
│   │   └── metrics.csv
│   └── ... (one folder per milestone)
└── venv/                    # Virtual environment
```

---*Last updated: [Date]*
