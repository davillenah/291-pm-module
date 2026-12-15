# Introduction

This document presents the schedule of @@ACTIVITIES@@ activities by the critical path method, the S-curve of financial and physical progress, and the man-hours by discipline.

# Design data

Each activity is declared with its discipline, its duration in working days, its predecessors with their lag, its cost in @@CURRENCY@@ and its man-hours (@@SOURCE@@). The S-curve is calculated in periods of @@PERIOD@@ days.

# General calculation methodology

With finish-to-start links, the forward pass gives the early dates and the backward pass, from the end of the project, the late ones:

$$ES_j = \max_i \left(EF_i + d_{ij}\right) \qquad EF_j = ES_j + D_j \qquad LF_i = \min_j \left(LS_j - d_{ij}\right) \qquad LS_i = LF_i - D_i$$

The total float is $TF = LS - ES$; the activities with no float make the critical path.

Where:

- $D$: duration of the activity, in working days.
- $d_{ij}$: lag of the link between predecessor $i$ and successor $j$, in days.
- $ES$, $EF$, $LS$, $LF$: early and late start and finish.

The cost and man-hours of each activity are spread evenly between its early start and finish; their cumulative sum at each period gives the S-curve.

# Calculation

@@TABLE@@

## S-curve

@@CURVE@@

## Man-hours by discipline

@@HOURS@@

# Results

The project takes @@DURATION@@ working days. The critical path is @@CRITICAL@@. The total cost is @@TOTAL_COST@@ @@CURRENCY@@ and the man-hours add up to @@TOTAL_HOURS@@.

# Conclusions

@@OPEN_MATTERS@@

# References

- Critical path method (CPM) with finish-to-start links.
- Activities, durations, costs and man-hours declared by the project, with their source.

# Annexes

## Annex A - Input data

The inputs are the activities with their discipline, duration, predecessors, cost and man-hours, the currency and the period of the S-curve.
