Project Overview: SafeKey is a high-performance data processing utility built to analyze and categorize password security levels on a massive scale. It handles diverse datasets, ranging from common password lists like SecLists (1M+ entries) to specific domain-related credentials.

Key Technical Capabilities:

Automated Labeling Engine: Implements a custom heuristic logic (made_label.py) to categorize passwords into three distinct levels: Weak (0), Medium (1), and Strong (2) based on length, complexity, and character entropy.

Big Data Processing: Optimized to read, strip, and process massive text files (e.g., 1000000-password-seclists.txt) and convert them into structured CSV formats for Machine Learning workflows.

Security Logic: Beyond basic complexity checks, the system detects advanced patterns like repeated characters to ensure high-quality labeling for cryptographic analysis.

Data Orchestration: Includes scripts for merging and managing multiple data sources (merge.py), ensuring a clean and centralized repository of security metadata.

Versatile Dataset Support: Successfully processed various lists including US/Indo cities, subdomains, and historical credential leaks for comprehensive security benchmarking.

Technical Stack:

Language: Python.

Data Formats: CSV, TXT, INI.

Library Focus: csv module for robust I/O operations and string processing.

