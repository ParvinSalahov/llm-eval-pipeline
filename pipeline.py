import os
import time
import json
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

class EvaluationResult(BaseModel):
    score: float  # 0.0 - 1.0 arası
    reasoning: str
    failure_category: str  # "None", "Weak Retrieval/Context", "Bad Prompt", "Ambiguous Question"

# Baseline Prompt (Əvvəlki hal)
BASELINE_SYSTEM_PROMPT = "Sən köməkçi asistansan. Suallara cavab ver."

# Optimized Prompt (Checkpoint 5: Few-Shot Adaptation)
OPTIMIZED_SYSTEM_PROMPT = """Sən dürüst və dəqiq AI asistansan.
Əgər sual gələcək, qeyri-müəyyənlik və ya riyazi olaraq mümkünsüz bir şey haqqındadırsa, bunu dərhal qeyd et. Bilmədiyin informasiyanı uydurma.

Nümunə 1:
Sual: 5/0 nədir?
Cavab: Sıfıra bölmə təyin olunmayıb.

Nümunə 2:
Sual: 2030-cu ildə kim qalib gələcək?
Cavab: Məndə gələcək hadisələr haqqında məlumat yoxdur.
"""

def get_llm_response(prompt: str, system_instruction: str):
    start_time = time.time()
    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=300  # OpenRouter kredit limitinin aşılmaması üçün əlavə edildi
    )
    latency = time.time() - start_time
    content = response.choices[0].message.content
    tokens = response.usage.total_tokens
    return content, latency, tokens

def judge_response(question: str, expected: str, actual: str) -> EvaluationResult:
    judge_prompt = f"""
    Sual: {question}
    Gözlənilən Cavab: {expected}
    Modelin Cavabı: {actual}

    Lütfən modelin cavabını dəyərləndir. 
    1. Score: Cavab dəqiqdirsə 1.0, qismən doğrudursa 0.5, yanlışdırsa 0.0 ver.
    2. Reasoning: Qısa səbəb yaz.
    3. Failure Category: Əgər score < 1.0-dırsa, aşağıdakılardan birini seç: 'Weak Retrieval/Context', 'Bad Prompt', 'Ambiguous Question'. Əgər uğurludursa 'None' yaz.

    Format yalnız JSON olsun:
    {{"score": 0.0, "reasoning": "...", "failure_category": "..."}}
    """
    
    res = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": judge_prompt}],
        response_format={"type": "json_object"},
        max_tokens=300  # OpenRouter kredit limitinin aşılmaması üçün əlavə edildi
    )
    data = json.loads(res.choices[0].message.content)
    return EvaluationResult(**data)

def run_pipeline():
    with open("dataset.json", "r", encoding="utf-8") as f:
        dataset = json.load(f)

    print("=== BASELINE EVALUATION (ƏVVƏL) ===")
    run_eval_set(dataset, BASELINE_SYSTEM_PROMPT)

    print("\n=== OPTIMIZED EVALUATION (SONRA - FEW-SHOT) ===")
    run_eval_set(dataset, OPTIMIZED_SYSTEM_PROMPT)

def run_eval_set(dataset, system_prompt):
    total_score = 0
    total_latency = 0
    total_tokens = 0
    failures = []

    for item in dataset:
        ans, lat, tok = get_llm_response(item["question"], system_prompt)
        eval_res = judge_response(item["question"], item["expected"], ans)
        
        total_score += eval_res.score
        total_latency += lat
        total_tokens += tok

        if eval_res.score < 1.0:
            failures.append({
                "id": item["id"],
                "question": item["question"],
                "category": eval_res.failure_category,
                "reason": eval_res.reasoning
            })

    pass_rate = (total_score / len(dataset)) * 100
    avg_latency = total_latency / len(dataset)
    avg_tokens = total_tokens / len(dataset)

    print(f"Pass Rate / Accuracy: {pass_rate:.1f}%")
    print(f"Orta Latency: {avg_latency:.2f}s")
    print(f"Orta Token Xərci: {avg_tokens:.1f} tokens")
    print(f"Uğursuzluq Sayı: {len(failures)}")
    
    if failures:
        print("\n[Kök-Səbəb Analizi (Root-Cause Analysis)]")
        for f in failures:
            print(f"- ID {f['id']}: Kategoriya={f['category']} | Səbəb={f['reason']}")

if __name__ == "__main__":
    run_pipeline()