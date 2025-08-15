#!/usr/bin/env python3

def process_data(data):
    """Process input data and return results."""
    return {"status": "success", "processed": len(data)}

def main():
    sample_data = ["item1", "item2", "item3"]
    result = process_data(sample_data)
    print(f"Processing complete: {result}")

if __name__ == "__main__":
    main()