import time
from app.rag import answer

# (question, expected keyword in answer or None if bot should hand off, expected language)
TESTS = [
    ("What is the hostel fee?", "60,000", "English"),
    ("What is the tuition fee per year?", "45,000", "English"),
    ("What is the exam fee per semester?", "1,500", "English"),
    ("What is the last date to pay fees?", "31 July", "English"),
    ("What is the late fee per day?", "500", "English"),
    ("When do classes begin?", "1 August", "English"),
    ("When is the first internal exam?", "15 September", "English"),
    ("When are the Diwali holidays?", "20 October", "English"),
    ("When do semester exams begin?", "10 December", "English"),
    ("What are the office timings?", "9:30", "English"),
    ("What is the last date to apply for scholarship?", "15 August", "English"),
    ("Who is eligible for merit scholarship?", "85", "English"),
    ("What documents are needed for scholarship?", "marksheet", "English"),
    ("hostel fees evlo irukku, enna panna venum?", "60,000", "Tanglish (Tamil in English letters)"),
    ("scholarship epdi apply panna venum, enna irukku?", "office", "Tanglish (Tamil in English letters)"),
    ("hostel fees kitna hai, mujhe batao", "60,000", "Hinglish (Hindi in English letters)"),
    ("छात्रवृत्ति की अंतिम तिथि क्या है?", "15", "Hindi"),
    ("விடுதி கட்டணம் எவ்வளவு?", "60,000", "Tamil"),
    ("Who is the president of USA?", None, "English"),
    ("What is the capital of France?", None, "English"),
]

correct = handoff_ok = lang_ok = 0
answerable = sum(1 for _, k, _ in TESTS if k)
unanswerable = len(TESTS) - answerable
times = []

for q, keyword, exp_lang in TESTS:
    time.sleep(5)  # free tier limit: 15 requests per minute
    t0 = time.time()
    try:
        text, conf, sources, lang = answer(q)
    except Exception as e:
        print(f"ERROR | {q} | {str(e)[:80]}")
        time.sleep(30)
        continue
    dt = time.time() - t0
    times.append(dt)
    if keyword is None:
        ok = text is None
        handoff_ok += ok
    else:
        ok = text is not None and keyword.lower() in text.lower()
        correct += ok
    lang_ok += (lang == exp_lang)
    print(f"{'PASS' if ok else 'FAIL'} | conf={conf:.2f} | {dt:.1f}s | {lang[:8]:8} | {q}")

print("\n--- RESULTS ---")
print(f"Answer accuracy:    {correct}/{answerable} = {100*correct/answerable:.0f}%")
print(f"Correct handoff:    {handoff_ok}/{unanswerable} = {100*handoff_ok/unanswerable:.0f}%")
print(f"Language detection: {lang_ok}/{len(TESTS)} = {100*lang_ok/len(TESTS):.0f}%")
if times:
    print(f"Average latency:    {sum(times)/len(times):.1f}s")