def print_accuracy_report(title, stats):
    print(f"\n=== {title} ===")
    print(f"Rows evaluated : {stats['rows']}")
    print(f"Accuracy       : {stats['accuracy']:.2%}" if stats["accuracy"] else "Accuracy: N/A")
    print(f"Correct        : {stats['correct']}")
    print(f"Incorrect      : {stats['incorrect']}")

def print_drift_report(drift_dict):
    print("\n=== DRIFT REPORT ===")
    for k, v in drift_dict.items():
        print(f"{k}: {v}")
