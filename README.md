This program can:

• Compresses sensor data in-place by removing duplicate LiDAR distance readings using a slow/fast two-pointer approach to save onboard memory 
• Prioritizes incoming cargo: Separates high-priority (even) package IDs to the front of the queue in a single pass using parity partitioning.
• Verifies dual-camera tracking: Cross-references package barcodes across two overhead sensors  using Hash Map sets.
• Validates diagnostic signals: Filters out electrical transmission noise and checks message symmetry with a two-pointer palindrome validator.
