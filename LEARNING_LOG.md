# Box Carrier - Learning Log

**Repository:** https://github.com/ejiroogagarue/ogagaa

**Philosophy:** Brick by brick. One milestone at a time. Prove it works with video + metrics.

---

## Daily Work Loop

Each day:
1. Run the sim and save a video
2. Change **one thing only**
3. Run again and compare metrics
4. Commit

**Rule:** If you can't point to the video difference, the change was not worth it.

---

## Milestone 0: Boot Test

**Status:** 🟡 In Progress

**Goal:** PyBullet runs, you can see one object.

**Date Started:** ___________

### Pass Criteria
- [ ] Box falls and settles
- [ ] No glitches or physics explosions
- [ ] Simulation runs smoothly

### Outputs
- [ ] `outputs/milestone_0/output.mp4` (5s video)
- [ ] `outputs/milestone_0/metrics.csv`

### What Changed, What Improved
*[Fill this in after running]*

---

### Experiment Log

| # | What I Changed | What Happened | Insight |
|---|----------------|---------------|---------|
| 1 | Initial run | | |
| 2 | | | |

---

### Questions That Came Up
1. 
2. 

---

### Ready for Milestone 1?
- [ ] Milestone 0 passed (all criteria checked)
- [ ] Video recorded
- [ ] Metrics saved
- [ ] One sentence summary written

**Date Completed:** ___________

---

## Milestone 1: Pick and Place with a Cheat

**Status:** ⏳ Not Started

**Goal:** Move 1 box from A to B using "magic glue" (constraint).

### Pass Criteria
- [ ] 5 successful pick-place cycles in a row
- [ ] Arm moves smoothly
- [ ] Box reaches target position

### Outputs
- [ ] `outputs/milestone_1/output.mp4` (10-30s video)
- [ ] `outputs/milestone_1/metrics.csv` (5 rows)

### What Changed, What Improved
*[Fill this in after running]*

---

## Milestone 2: Add a Pallet Grid

**Status:** ⏳ Not Started

**Goal:** Place into a fixed grid slot instead of random target.

### Pass Criteria
- [ ] Fill 4 slots cleanly
- [ ] Boxes placed in correct positions

### Outputs
- [ ] Video of 4 placements
- [ ] CSV: slot_index, placement_error_x, placement_error_y, placement_error_z

---

## Milestone 3: Add a Second Box

**Status:** ⏳ Not Started

**Goal:** Pick one box without disturbing the other.

### Pass Criteria
- [ ] 2 picks succeed
- [ ] No "explosions"
- [ ] No box flying away unexpectedly

---

## Milestone 4: Make a "Wall"

**Status:** ⏳ Not Started

**Goal:** Simulate tight packing on one face.

### Pass Criteria
- [ ] Extract 3 boxes without causing more than 2 boxes to fall
- [ ] Pile remains mostly stable

---

## Milestone 5: Add 3 Walls (Container Shape)

**Status:** ⏳ Not Started

**Goal:** Introduce tight space without full complexity.

### Pass Criteria
- [ ] 3 extract and place cycles complete
- [ ] No major avalanches

---

## Milestone 6: Add "Pull Then Glue"

**Status:** ⏳ Not Started

**Goal:** Friction pull 30% before the constraint attaches.

### Pass Criteria
- [ ] 3 successful pulls without avalanche
- [ ] Pull distance achieved before glue

---

## Milestone 7: Remove Glue for 1 Real Pick

**Status:** ⏳ Not Started

**Goal:** One true grip pick in the container.

### Pass Criteria
- [ ] 1 clean pick and place without slip
- [ ] Box doesn't fall from gripper

---

## Milestone 8: Scale Count Gradually

**Status:** ⏳ Not Started

### Scaling Steps
- [ ] 12 boxes → 20 boxes (10 successful cycles)
- [ ] 20 boxes → 35 boxes (10 successful cycles)
- [ ] 35 boxes → 50 boxes (10 successful cycles) **← FINAL GOAL**

### Pass Criteria for Each Scale
- [ ] 10 successful cycles in a row
- [ ] Avalanche events rare and explainable

---

## Final Success Metrics

| Metric | Target | Achieved |
|--------|--------|----------|
| Extraction Success | >90% | |
| Pile Stability (Avalanches) | 0-2 events max | |
| Cycle Time | <15 sec | |
| Pallet Drift | <2cm | |

---

## Notes & Ideas

*Space for thoughts, ideas, or things to explore later:*

- 
- 

---

*Last updated: [Date]*
