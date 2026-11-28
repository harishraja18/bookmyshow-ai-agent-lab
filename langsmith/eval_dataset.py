"""
Evaluation dataset and runner for BookMyShow agents.
Benchmark your agent on retrieval accuracy, seat checks, and tool calling!
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Standard test cases for BookMyShow agent
EVAL_DATASET = [
    {
        "id": "tc-1",
        "input": "What movies are showing in Mumbai?",
        "expected_tool": "search_movies",
        "expected_keywords": ["Dune", "Across the Spider-Verse"]
    },
    {
        "id": "tc-2",
        "input": "Give me the synopsis and rating of Interstellar.",
        "expected_tool": "get_movie_details",
        "expected_keywords": ["8.7", "Earth", "NASA"]
    },
    {
        "id": "tc-3",
        "input": "What are the showtimes and IMAX ticket prices for Dune: Part Two in Mumbai?",
        "expected_tool": "find_showtimes",
        "expected_keywords": ["sh-101", "sh-102", "PVR INOX"]
    },
    {
        "id": "tc-4",
        "input": "Check if seat E1 is available for show sh-101.",
        "expected_tool": "check_seat_availability",
        "expected_keywords": ["Available", "sh-101"]
    },
    {
        "id": "tc-5",
        "input": "Book seat A1 for Harish at harish@test.com for show sh-101",
        "expected_tool": "book_movie_tickets",
        "expected_keywords": ["Booking Confirmed", "BMS-"]
    }
]

def run_agent_evaluations():
    """Run test cases against the agent and print pass/fail score."""
    from langchain.example_solution import run_example_langchain_agent

    print("=" * 60)
    print("📊 Running Evaluation Benchmark on BookMyShow Agent")
    print("=" * 60)

    passed = 0
    total = len(EVAL_DATASET)

    for item in EVAL_DATASET:
        print(f"\n[Test Case {item['id']}]: '{item['input']}'")
        try:
            output = run_example_langchain_agent(item["input"])
            
            # Check keyword presence
            matches = [kw for kw in item["expected_keywords"] if kw.lower() in output.lower()]
            success = len(matches) > 0

            if success:
                print(f"  Result: ✅ PASSED (matched keywords: {matches})")
                passed += 1
            else:
                print(f"  Result: ❌ FAILED (missing expected keywords: {item['expected_keywords']})")
                print(f"  Agent Output: {output[:150]}...")
        except Exception as e:
            print(f"  Result: ❌ ERROR ({e})")

    print("\n" + "=" * 60)
    print(f"Final Score: {passed}/{total} ({int((passed/total)*100)}%) passed")
    print("=" * 60)

if __name__ == "__main__":
    run_agent_evaluations()
